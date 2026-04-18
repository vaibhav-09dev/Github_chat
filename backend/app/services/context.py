def build_context(results):
    context = ""

    for match in results["matches"]:
        context += f"""
File: {match['metadata']['file']}

Code:
{match['metadata'].get('text', '')}

Score: {match['score']}
"""

    return context