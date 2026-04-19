import sys
from search_tool import search_web
from summarizer import summarize_topic_with_sources
from file_writer import create_output_folder, save_summary, save_sources

def main():
    if len(sys.argv) < 2:
        print('Usage: python research_agent.py "your topic here"')
        return

    topic = sys.argv[1]

    print("Searching web...")
    sources = search_web(topic)

    print("Summarizing results...")
    summary = summarize_topic_with_sources(topic, sources)

    folder = create_output_folder(topic)
    summary_path = save_summary(folder, summary)
    sources_path = save_sources(folder, sources)

    print("Research complete.")
    print(f"Summary saved to: {summary_path}")
    print(f"Sources saved to: {sources_path}")

if __name__ == "__main__":
    main()