package com.orbit.beam;

import org.apache.beam.sdk.transforms.DoFn;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

import com.google.api.client.json.JsonFactory;
import com.google.api.client.json.gson.GsonFactory;
import com.google.api.services.bigquery.model.TableRow;

/**
 * Parses a raw PubSub JSON payload into a {@link TableRow}.
 *
 * <p>The clickstream collector publishes one JSON object per event, e.g.
 * <pre>
 *   {"event_id":"e-1","customer_id":"c-99","event_type":"page_view",
 *    "url":"/cart","event_ts":"2025-02-01T10:00:00Z"}
 * </pre>
 *
 * <p>Payloads that fail to parse are dropped with a warning -- they're rare
 * (mostly health-check pings the LB injects) and not worth failing the bundle.
 */
class ParseEventFn extends DoFn<String, TableRow> {

  private static final Logger LOG = LoggerFactory.getLogger(ParseEventFn.class);
  private static final JsonFactory JSON = GsonFactory.getDefaultInstance();

  @ProcessElement
  public void process(ProcessContext c) {
    String payload = c.element();
    try {
      TableRow row = JSON.fromString(payload, TableRow.class);
      c.output(row);
    } catch (Exception e) {
      // swallow -- see class javadoc. count these in a metric if it ever spikes.
      LOG.warn("could not parse event payload (len={}): {}", payload.length(), e.toString());
    }
  }
}
