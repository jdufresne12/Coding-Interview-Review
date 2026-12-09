def summarize_results(results: list[str]) -> dict:
    summary = {"total": len(results), "passed": results.count("PASS"), "failed": results.count("FAIL"), "pass_rate": 0.0}
    if summary.get("total") != 0:
        summary["pass_rate"] = (summary.get("passed") / summary.get("total")) * 100

    return summary


results = ["PASS", "FAIL", "PASS", "PASS", "FAIL"]
print(summarize_results(results))