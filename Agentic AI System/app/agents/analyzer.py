def batch_data(data, batch_size=2):
    """
    Manual batching logic (MANDATORY)
    """
    for i in range(0, len(data), batch_size):
        yield data[i:i + batch_size]

def analyzer_agent(data):
    analyzed = []

    for batch in batch_data(data):
        analyzed.append(f"Processed batch: {batch}")

    return analyzed
