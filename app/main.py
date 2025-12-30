from flask import Flask
import random
import time

from opentelemetry import trace
from opentelemetry.instrumentation.flask import FlaskInstrumentor
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter

app = Flask(__name__)

trace.set_tracer_provider(TracerProvider())
tracer = trace.get_tracer(__name__)

span_processor = BatchSpanProcessor(
    OTLPSpanExporter(endpoint="http://otel-collector:4318/v1/traces")
)
trace.get_tracer_provider().add_span_processor(span_processor)

FlaskInstrumentor().instrument_app(app)

@app.route("/health")
def health():
    return "ok"

@app.route("/api")
def api():
    with tracer.start_as_current_span("api-handler"):
        delay = random.uniform(0.05, 1.5)
        time.sleep(delay)

        if random.random() < 0.05:
            return "error", 500

        return "success", 200

app.run(host="0.0.0.0", port=8080)