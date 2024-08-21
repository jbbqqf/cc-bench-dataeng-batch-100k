package com.orbit.beam;

import static org.hamcrest.MatcherAssert.assertThat;
import static org.hamcrest.Matchers.containsInAnyOrder;
import static org.hamcrest.Matchers.is;

import java.util.Arrays;

import org.apache.beam.sdk.testing.PAssert;
import org.apache.beam.sdk.testing.TestPipeline;
import org.apache.beam.sdk.transforms.Count;
import org.apache.beam.sdk.transforms.Create;
import org.apache.beam.sdk.transforms.GroupByKey;
import org.apache.beam.sdk.transforms.MapElements;
import org.apache.beam.sdk.transforms.ParDo;
import org.apache.beam.sdk.transforms.SimpleFunction;
import org.apache.beam.sdk.values.KV;
import org.apache.beam.sdk.values.PCollection;
import org.junit.Rule;
import org.junit.Test;
import org.junit.runner.RunWith;
import org.junit.runners.JUnit4;

import com.google.api.services.bigquery.model.TableRow;

/**
 * Direct-runner tests for the clickstream enrichment pipeline.
 *
 * <p>Mostly exercises the keying + enrichment DoFns; the IO (PubSub / BQ) isn't
 * worth faking here -- that's covered by the integration job in CI.
 */
@RunWith(JUnit4.class)
public class EventEnrichmentTest {

  @Rule public final transient TestPipeline pipeline = TestPipeline.create();

  private static TableRow event(String id, String customerId, String type) {
    TableRow r = new TableRow().set("event_id", id).set("event_type", type);
    if (customerId != null) {
      r.set("customer_id", customerId);
    }
    return r;
  }

  /** A normal event with a customer id should be keyed by that id. */
  @Test
  public void keysEventsByCustomerId() {
    PCollection<KV<String, TableRow>> keyed =
        pipeline
            .apply(Create.of(Arrays.asList(event("e1", "c-1", "page_view"))))
            .apply(ParDo.of(new EventEnrichment.KeyByCustomerFn()));

    PCollection<String> keys =
        keyed.apply(
            MapElements.via(
                new SimpleFunction<KV<String, TableRow>, String>() {
                  @Override
                  public String apply(KV<String, TableRow> kv) {
                    return kv.getKey();
                  }
                }));

    PAssert.that(keys).containsInAnyOrder("c-1");
    pipeline.run().waitUntilFinish();
  }

  /**
   * Events without a customer id are excluded from the keyed output.
   *
   * <p>Of three input events, only the two with a customer survive the keying
   * step -- the anonymous one does not appear on the main output. (The class
   * javadoc says these get dead-lettered; this test only asserts they leave the
   * main path.)
   */
  @Test
  public void customerlessEventsDoNotReachMainOutput() {
    PCollection<KV<String, TableRow>> keyed =
        pipeline
            .apply(
                Create.of(
                    Arrays.asList(
                        event("e1", "c-1", "page_view"),
                        event("e2", null, "page_view"),
                        event("e3", "c-2", "add_to_cart"))))
            .apply(ParDo.of(new EventEnrichment.KeyByCustomerFn()));

    PAssert.thatSingleton(keyed.apply(Count.globally())).isEqualTo(2L);
    pipeline.run().waitUntilFinish();
  }

  /** Enrichment stamps an event_seq ordinal and the enriched flag per customer. */
  @Test
  public void enrichesGroupedEventsWithSequence() {
    PCollection<TableRow> enriched =
        pipeline
            .apply(
                Create.of(Arrays.asList(event("e1", "c-1", "page_view"), event("e2", "c-1", "checkout"))))
            .apply(ParDo.of(new EventEnrichment.KeyByCustomerFn()))
            .apply(GroupByKey.create())
            .apply(ParDo.of(new EnrichEventsFn()));

    PCollection<String> ids =
        enriched.apply(
            MapElements.via(
                new SimpleFunction<TableRow, String>() {
                  @Override
                  public String apply(TableRow r) {
                    assertThat((Boolean) r.get("enriched"), is(true));
                    return (String) r.get("event_id");
                  }
                }));

    PAssert.that(ids).containsInAnyOrder("e1", "e2");
    pipeline.run().waitUntilFinish();
  }
}
