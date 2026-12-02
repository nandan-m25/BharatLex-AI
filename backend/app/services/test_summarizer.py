from app.services.summarizer import generate_summary

sample_text = """
Artificial Intelligence is transforming the legal industry.
Legal documents contain important information.
Lawyers spend considerable time reading lengthy documents.
AI can help summarize these documents.
This saves time and improves efficiency.
"""

summary = generate_summary(sample_text, max_sentences=3)

print("\nORIGINAL TEXT:")
print(sample_text)

print("\nGENERATED SUMMARY:")
print(summary)

print("\nSummarization test completed successfully!")