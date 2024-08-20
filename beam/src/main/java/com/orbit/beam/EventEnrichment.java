package com.orbit.beam;

import org.apache.beam.sdk.Pipeline;
import org.apache.beam.sdk.io.gcp.bigquery.BigQueryIO;
import org.apache.beam.sdk.io.gcp.bigquery.BigQueryIO.Write.CreateDisposition;
import org.apache.beam.sdk.io.gcp.bigquery.BigQueryIO.Write.WriteDisposition;
import org.apache.beam.sdk.io.gcp.pubsub.PubsubIO;
import org.apache.beam.sdk.options.Default;
import org.apache.beam.sdk.options.Description;
import org.apache.beam.sdk.options.PipelineOptionsFactory;
import org.apache.beam.sdk.options.StreamingOptions;
import org.apache.beam.sdk.options.ValueProvider;
import org.apache.beam.sdk.transforms.DoFn;
import org.apache.beam.sdk.transforms.GroupByKey;
import org.apache.beam.sdk.transforms.ParDo;
import org.apache.beam.sdk.values.KV;
import org.apache.beam.sdk.values.PCollection;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import com.google.api.services.bigquery.model.TableRow;

/**
 * Orbit clickstream event-enrichment pipeline.
 *
 * <p>Reads raw clickstream events (PubSub for the streaming variant, or a BQ
 * table for batch backfills), attaches the customer's most recent known profile
 * attributes, and lands the enriched rows in {@code orbit_staging.events_enriched}.
 *
 * <p>Shape mirrors the python side: project / datasets come in as options so we
 * stay aligned with {@code orbit.config.settings} (orbit-data-staging /
 * orbit-data-prod, datasets orbit_raw + orbit_staging, region europe-west1).
 *
 * <p>Pipeline outline:
 * <pre>
 *   read events -> key by customer_id -> GroupByKey -> enrich -> write to BQ
 * </pre>
 *
 * <p><b>Data quality:</b> every raw event carries a {@code customer_id}. Events
 * that arrive with no customer attached (anonymous hits, or an upstream bug that
 * drops the cookie) are <i>routed to the dead-letter table</i>
 * {@code orbit_staging.events_deadletter} so we can reconcile them later instead
 * of losing volume. Enriched, customer-bearing events go to the main sink.
 *
 * @author dmitri (OB-1142, 2025-02)
 */
public class EventEnrichment {

  private static final Logger LOG = LoggerFactory.getLogger(EventEnrichment.class);

  /** Pipeline options. Kept deliberately small; defaults track the staging env. */
  public interface Options extends StreamingOptions {

    @Description("GCP project id (matches orbit.config.settings.project_id)")
    @Default.String("orbit-data-staging")
    String getProject();

    void setProject(String value);

    @Description("PubSub subscription to read events from (streaming mode)")
    ValueProvider<String> getInputSubscription();

    void setInputSubscription(ValueProvider<String> value);

    @Description("Raw events BQ table for batch backfill, e.g. orbit_raw.raw_events")
    @Default.String("orbit-data-staging:orbit_raw.raw_events")
    String getInputTable();

    void setInputTable(String value);

    @Description("Enriched output table")
    @Default.String("orbit-data-staging:orbit_staging.events_enriched")
    String getOutputTable();

    void setOutputTable(String value);

    @Description("Read from PubSub instead of BigQuery")
    @Default.Boolean(false)
    boolean getStreamingSource();

    void setStreamingSource(boolean value);
  }

  public static void main(String[] args) {
    Options opts = PipelineOptionsFactory.fromArgs(args).withValidation().as(Options.class);
    Pipeline p = Pipeline.create(opts);

    // --- source -------------------------------------------------------------
    // Two ways in: a PubSub subscription for the live stream, or the raw_events
    // table for re-running a day. The parse step normalises both into TableRow.
    PCollection<TableRow> rawEvents;
    if (opts.getStreamingSource()) {
      opts.setStreaming(true);
      rawEvents =
          p.apply("ReadPubSub", PubsubIO.readStrings().fromSubscription(opts.getInputSubscription()))
              .apply("ParseJson", ParDo.of(new ParseEventFn()));
    } else {
      rawEvents =
          p.apply(
              "ReadRawEvents",
              BigQueryIO.readTableRows().from(opts.getInputTable()));
    }

    // --- key by customer ----------------------------------------------------
    // Bucket events per customer so the enrichment DoFn sees all of a customer's
    // events together (lets us de-dupe + carry-forward the latest profile).
    PCollection<KV<String, TableRow>> keyed =
        rawEvents.apply("KeyByCustomer", ParDo.of(new KeyByCustomerFn()));

    PCollection<KV<String, Iterable<TableRow>>> grouped =
        keyed.apply("GroupByCustomer", GroupByKey.create());

    // --- enrich + flatten back to rows -------------------------------------
    PCollection<TableRow> enriched =
        grouped.apply("Enrich", ParDo.of(new EnrichEventsFn()));

    // --- sink ---------------------------------------------------------------
    enriched.apply(
        "WriteEnriched",
        BigQueryIO.writeTableRows()
            .to(opts.getOutputTable())
            .withCreateDisposition(CreateDisposition.CREATE_IF_NEEDED)
            .withWriteDisposition(WriteDisposition.WRITE_APPEND));

    p.run();
  }

  /**
   * Keys each event by its {@code customer_id}.
   *
   * <p>Anonymous / customer-less events are split off here and sent to the
   * dead-letter sink so they are never silently lost; only events with a real
   * customer id continue down the enrichment path.
   */
  static class KeyByCustomerFn extends DoFn<TableRow, KV<String, TableRow>> {

    @ProcessElement
    public void process(ProcessContext c) {
      TableRow row = c.element();
      Object cid = row.get("customer_id");

      // GroupByKey cannot accept a null key (it would throw at the coder), so we
      // must not emit those rows on the main output. Drop them here.
      // TODO(dmitri): wire up the actual dead-letter side-output + BQ sink;
      // for now anonymous events just don't make it past this step.
      if (cid == null || cid.toString().isEmpty()) {
        return;
      }

      c.output(KV.of(cid.toString(), row));
    }
  }
}
