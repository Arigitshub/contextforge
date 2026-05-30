import os
import sys
import re
import argparse
import json

def extract_metrics(transcript_text):
    """
    Applies rule-based cognitive heuristics to extract somatic logs, 
    relational conflicts, and action items from raw transcripts.
    """
    metrics = {
        "somatic_logs": [],
        "relational_conflicts": [],
        "action_items": []
    }
    
    # Text search patterns
    somatic_keywords = [r"feel", r"tired", r"sleep", r"hurt", r"pain", r"exhausted", r"breath", r"anxious", r"stressed", r"diet", r"eat", r"hungry"]
    conflict_keywords = [r"fight", r"argue", r"mad", r"angry", r"disagree", r"conflict", r"friction", r"irritated", r"clash"]
    action_keywords = [r"need to", r"must", r"plan to", r"will do", r"have to", r"should", r"todo", r"action", r"fix", r"write"]
    
    # Split text into lines/sentences
    sentences = re.split(r'(?<=[.!?])\s+', transcript_text)
    
    for sentence in sentences:
        sentence_clean = sentence.strip()
        if not sentence_clean:
            continue
            
        # Check Somatic Matcher
        for kw in somatic_keywords:
            if re.search(r'\b' + kw, sentence_clean, re.IGNORECASE):
                metrics["somatic_logs"].append(sentence_clean)
                break
                
        # Check Conflict Matcher
        for kw in conflict_keywords:
            if re.search(r'\b' + kw, sentence_clean, re.IGNORECASE):
                metrics["relational_conflicts"].append(sentence_clean)
                break
                
        # Check Action Matcher
        for kw in action_keywords:
            if re.search(r'\b' + kw, sentence_clean, re.IGNORECASE):
                metrics["action_items"].append(sentence_clean)
                break
                
    return metrics

def generate_markdown_report(filename, metrics):
    """Compiles extracted metrics into a structured markdown document."""
    report = []
    report.append(f"# ContextForge Cognitive Extraction Report")
    report.append(f"**Source File:** {os.path.basename(filename)}")
    report.append(f"**Processed Date:** {time_str()}\n")
    report.append("---")
    
    # 1. Somatic Logs
    report.append(f"\n## 🧠 Somatic & Physiological Logs")
    if metrics["somatic_logs"]:
        for item in metrics["somatic_logs"]:
            report.append(f"- {item}")
    else:
        report.append("*No somatic indicators detected.*")
        
    # 2. Relational Conflicts
    report.append(f"\n## 🤝 Relational Friction & Conflicts")
    if metrics["relational_conflicts"]:
        for item in metrics["relational_conflicts"]:
            report.append(f"- {item}")
    else:
        report.append("*No relational conflicts detected.*")
        
    # 3. Action Items
    report.append(f"\n## ⚡ Action Items & Commitments")
    if metrics["action_items"]:
        for item in metrics["action_items"]:
            report.append(f"- [ ] {item}")
    else:
        report.append("*No action items detected.*")
        
    return "\n".join(report)

def time_str():
    import datetime
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def main():
    parser = argparse.ArgumentParser(description="ContextForge: Post-process transcripts for structured Life OS vaults")
    parser.add_argument("input_file", help="Path to raw text/markdown transcript file")
    parser.add_argument("--output", help="Override output path (default: creates [input_file]_forge.md)")
    parser.add_argument("--json", action="store_true", help="Output extraction metrics as JSON file")
    args = parser.parse_args()
    
    if not os.path.exists(args.input_file):
        print(f"Error: File not found at '{args.input_file}'")
        sys.exit(1)
        
    with open(args.input_file, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
        
    print(f"[*] Parsing {args.input_file} using ContextForge pipeline...")
    metrics = extract_metrics(content)
    
    report = generate_markdown_report(args.input_file, metrics)
    
    output_path = args.output if args.output else f"{os.path.splitext(args.input_file)[0]}_forge.md"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"[✓] Saved Markdown Summary: {output_path}")
    
    if args.json:
        json_path = f"{os.path.splitext(args.input_file)[0]}_forge.json"
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(metrics, f, indent=2)
        print(f"[✓] Saved JSON metrics: {json_path}")

if __name__ == "__main__":
    main()
