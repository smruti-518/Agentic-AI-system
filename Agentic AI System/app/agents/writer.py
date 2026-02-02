def writer_agent(analysis):
    report = "FINAL REPORT:\n"

    for item in analysis:
        report += f"- {item}\n"

    return report
