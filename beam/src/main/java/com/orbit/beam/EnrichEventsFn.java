package com.orbit.beam;

import java.util.ArrayList;
import java.util.List;

import org.apache.beam.sdk.transforms.DoFn;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import com.google.api.services.bigquery.model.TableRow;

/**
 * Enriches a customer's grouped events with a couple of derived attributes.
 *
 * <p>Input is one {@code KV<customerId, Iterable<event>>} per customer (the
 * output of the {@code GroupByKey} in {@link EventEnrichment}). For each customer
 * we:
 * <ul>
 *   <li>stamp {@code customer_id} back onto every row (defensive -- the source
 *       row already has it, but downstream marts assume it's always present),</li>
 *   <li>compute a per-customer {@code event_seq} ordinal so analysts can window
 *       within a customer without another GROUP BY,</li>
 *   <li>flag the first event in the group as {@code is_first_in_batch}.</li>
 * </ul>
 *
 * <p>Note the grouping guarantees the key is non-null here, so we never have to
 * re-check for an absent customer (those were diverted upstream).
 */
class EnrichEventsFn
    extends DoFn<org.apache.beam.sdk.values.KV<String, Iterable<TableRow>>, TableRow> {

  private static final Logger LOG = LoggerFactory.getLogger(EnrichEventsFn.class);

  @ProcessElement
  public void process(ProcessContext c) {
    String customerId = c.element().getKey();
    Iterable<TableRow> events = c.element().getValue();

    // materialise so we can assign a stable ordinal; per-customer cardinality is
    // small (a session's worth of hits) so this is fine to hold in memory.
    List<TableRow> rows = new ArrayList<>();
    for (TableRow r : events) {
      rows.add(r);
    }

    int seq = 0;
    for (TableRow r : rows) {
      TableRow out = r.clone();
      out.set("customer_id", customerId);
      out.set("event_seq", seq);
      out.set("is_first_in_batch", seq == 0);
      // enriched flag lets the staging view distinguish backfilled rows
      out.set("enriched", true);
      c.output(out);
      seq++;
    }
  }
}
