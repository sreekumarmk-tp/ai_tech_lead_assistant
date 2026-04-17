
from graph.pipeline import build_graph
from schemas.output_schema import format_output

app = build_graph()

def run(input_text):
    result = app.invoke({"input": input_text})
    return {
        "plan": format_output(result.get("plan")),
        "review": format_output(result.get("review")),
        "estimation": format_output(result.get("estimation")),
        "report": result.get("report")
    }
