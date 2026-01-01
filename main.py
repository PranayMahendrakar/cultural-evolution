"""
Global Cultural Evolution Observatory
Maps cultural evolution through linguistic, artistic, and behavioral patterns
Author: Pranay M
"""

import ollama
import json
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, field, asdict
from typing import List, Dict, Optional
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.tree import Tree
from rich.prompt import Prompt, Confirm
from rich.progress import Progress, SpinnerColumn, TextColumn
import sys

console = Console()
MODEL = "llama3.2"
DATA_DIR = Path("cultural_data")
DATA_DIR.mkdir(exist_ok=True)


@dataclass
class CulturalTrait:
    """A cultural trait or meme"""
    id: str
    name: str
    domain: str  # linguistic, artistic, behavioral, technological, religious, political
    origin_region: str
    origin_period: str
    description: str
    variants: List[str] = field(default_factory=list)
    spread_pattern: str = ""
    current_prevalence: Dict[str, float] = field(default_factory=dict)


@dataclass  
class CulturalSnapshot:
    """Cultural state at a point in time"""
    timestamp: str
    region: str
    traits: List[str]
    dominant_values: List[str]
    linguistic_features: Dict[str, any]
    artistic_trends: List[str]
    social_norms: List[str]


class LinguisticAnalyzer:
    """Analyze linguistic evolution"""
    
    def analyze_language_change(self, language: str, period: str) -> str:
        """Analyze language evolution over time"""
        prompt = f"""Analyze linguistic evolution:

LANGUAGE: {language}
PERIOD: {period}

Examine:
1. **Phonological Changes**: Sound shifts and patterns
2. **Lexical Evolution**: New words, borrowings, archaisms
3. **Grammatical Shifts**: Structural changes
4. **Semantic Drift**: Meaning changes
5. **Sociolinguistic Factors**: Social drivers of change
6. **Contact Effects**: Influence from other languages
7. **Future Trajectory**: Predicted directions

Provide scholarly linguistic analysis."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']
    
    def compare_dialects(self, language: str, dialects: List[str]) -> str:
        """Compare dialect evolution"""
        prompt = f"""Compare dialect evolution within {language}:

DIALECTS: {json.dumps(dialects)}

Analyze:
1. **Historical Divergence**: When and why dialects split
2. **Distinctive Features**: Key differences
3. **Mutual Intelligibility**: Current understanding levels
4. **Convergence/Divergence**: Current trends
5. **Social Attitudes**: Prestige and stigma
6. **Digital Age Effects**: Internet's impact on dialects"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


class ArtisticEvolutionTracker:
    """Track evolution of artistic expression"""
    
    def analyze_movement(self, art_form: str, movement: str) -> str:
        """Analyze an artistic movement"""
        prompt = f"""Analyze the evolution of this artistic movement:

ART FORM: {art_form}
MOVEMENT: {movement}

Examine:
1. **Origins**: Where, when, why it emerged
2. **Key Innovators**: Founding figures
3. **Core Aesthetics**: Defining characteristics
4. **Cultural Context**: Social conditions enabling it
5. **Evolution**: How it changed over time
6. **Influence**: Impact on subsequent movements
7. **Current Status**: Living legacy or historical

Provide art historical analysis."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']
    
    def predict_trends(self, art_form: str, current_trends: List[str]) -> str:
        """Predict future artistic trends"""
        prompt = f"""Predict artistic evolution:

ART FORM: {art_form}
CURRENT TRENDS: {json.dumps(current_trends)}

Based on historical patterns, predict:
1. **Near-term** (1-3 years): Emerging movements
2. **Medium-term** (5-10 years): Major shifts
3. **Technological Impact**: How tech will change art
4. **Cultural Drivers**: Social forces shaping art
5. **Counter-movements**: Expected reactions
6. **Synthesis**: Likely hybrid forms"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


class BehavioralPatternAnalyzer:
    """Analyze behavioral and social pattern evolution"""
    
    def analyze_social_practice(self, practice: str, regions: List[str]) -> str:
        """Analyze how a social practice evolved"""
        prompt = f"""Analyze the cultural evolution of this practice:

PRACTICE: {practice}
REGIONS: {json.dumps(regions)}

Examine:
1. **Origins**: How and where it began
2. **Spread Pattern**: How it diffused across cultures
3. **Adaptations**: Regional variations
4. **Functional Role**: What need it serves
5. **Transmission**: How it's taught/learned
6. **Modernization**: How it's adapting to modern life
7. **Cross-cultural**: Universal vs. particular aspects"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']
    
    def analyze_value_shift(self, value: str, region: str, timeframe: str) -> str:
        """Analyze value changes over time"""
        prompt = f"""Analyze cultural value evolution:

VALUE: {value}
REGION: {region}
TIMEFRAME: {timeframe}

Examine:
1. **Historical Status**: Past importance
2. **Change Trajectory**: How has it evolved
3. **Generational Differences**: Age cohort variations
4. **Drivers of Change**: What caused shifts
5. **Current State**: Present importance
6. **Future Outlook**: Expected trajectory
7. **Comparison**: How this region differs from others"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


class CulturalDiffusionMapper:
    """Map how cultural traits spread"""
    
    def trace_diffusion(self, trait: str, origin: str) -> str:
        """Trace diffusion of a cultural trait"""
        prompt = f"""Trace the global diffusion of this cultural trait:

TRAIT: {trait}
ORIGIN: {origin}

Map:
1. **Initial Emergence**: Where and when it started
2. **Early Spread**: First areas of adoption
3. **Diffusion Mechanisms**: How it spread (trade, conquest, media)
4. **Barriers**: What slowed spread
5. **Adaptations**: How it changed as it spread
6. **Current Distribution**: Global presence today
7. **Reverse Flows**: Has it influenced the origin culture?

Provide a diffusion analysis with approximate timeline."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']
    
    def identify_cultural_hubs(self, domain: str, period: str) -> str:
        """Identify cultural innovation hubs"""
        prompt = f"""Identify cultural innovation hubs:

DOMAIN: {domain}
PERIOD: {period}

Identify:
1. **Major Hubs**: Centers of cultural innovation
2. **Hub Characteristics**: What makes them innovative
3. **Network Effects**: How hubs connect
4. **Diffusion Patterns**: How innovations spread from hubs
5. **Rise and Decline**: Hub lifecycle patterns
6. **Current Hubs**: Today's cultural innovation centers
7. **Emerging Hubs**: Rising cultural centers"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


class CrossCulturalComparator:
    """Compare cultures and find patterns"""
    
    def compare_cultures(self, culture1: str, culture2: str, dimension: str) -> str:
        """Compare two cultures on a dimension"""
        prompt = f"""Compare cultural evolution:

CULTURE 1: {culture1}
CULTURE 2: {culture2}
DIMENSION: {dimension}

Compare:
1. **Historical Trajectories**: Different paths taken
2. **Key Divergences**: When and why they diverged
3. **Convergences**: Where they're becoming similar
4. **Mutual Influence**: How they've affected each other
5. **Structural Similarities**: Deep pattern matches
6. **Current Differences**: Present-day contrasts
7. **Future Convergence/Divergence**: Predicted trends"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']
    
    def find_universals(self, domain: str) -> str:
        """Find cultural universals in a domain"""
        prompt = f"""Identify cultural universals in:

DOMAIN: {domain}

Analyze:
1. **True Universals**: Present in all known cultures
2. **Near-Universals**: Present in most cultures
3. **Statistical Universals**: Common patterns
4. **Explanations**: Why these are universal
5. **Exceptions**: Notable exceptions and why
6. **Deep Structure**: Underlying universal patterns
7. **Implications**: What universals tell us about human nature"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


class CulturalEvolutionReporter:
    """Generate cultural evolution reports"""
    
    def generate_report(self, topic: str, scope: str, period: str) -> str:
        """Generate comprehensive cultural evolution report"""
        prompt = f"""Generate a cultural evolution report:

TOPIC: {topic}
SCOPE: {scope}
PERIOD: {period}

Create a report covering:
1. **Executive Summary**
2. **Historical Background**
3. **Key Patterns and Trends**
4. **Regional Variations**
5. **Driving Forces**
6. **Current State**
7. **Future Projections**
8. **Cross-cultural Comparisons**
9. **Implications for Policy/Practice**
10. **Research Gaps**

Write as a scholarly but accessible report."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


# ============= CLI Interface =============

def show_banner():
    banner = """
╔══════════════════════════════════════════════════════════════╗
║       🌍 Global Cultural Evolution Observatory 🌍            ║
║          Tracking Human Cultural Development                 ║
║                    Author: Pranay M                          ║
╚══════════════════════════════════════════════════════════════╝
    """
    console.print(Panel(banner, style="bold blue"))


def show_menu():
    table = Table(title="Cultural Observatory", show_header=False, box=None)
    table.add_column("Option", style="cyan")
    table.add_column("Description")
    
    table.add_row("1", "🗣️ Linguistic Evolution")
    table.add_row("2", "🎨 Artistic Movement Analysis")
    table.add_row("3", "👥 Behavioral Pattern Analysis")
    table.add_row("4", "🌊 Cultural Diffusion Mapping")
    table.add_row("5", "⚖️ Cross-Cultural Comparison")
    table.add_row("6", "🔍 Find Cultural Universals")
    table.add_row("7", "📊 Value Shift Analysis")
    table.add_row("8", "📑 Generate Evolution Report")
    table.add_row("0", "🚪 Exit")
    
    console.print(table)


def linguistic_evolution():
    language = Prompt.ask("Language", default="English")
    period = Prompt.ask("Time period", default="20th-21st century")
    
    analyzer = LinguisticAnalyzer()
    
    with Progress(SpinnerColumn(), TextColumn("Analyzing...")) as progress:
        task = progress.add_task("", total=None)
        analysis = analyzer.analyze_language_change(language, period)
    
    console.print(Panel(analysis, title=f"Linguistic Evolution: {language}"))


def artistic_analysis():
    art_form = Prompt.ask("Art form", default="visual art")
    movement = Prompt.ask("Movement", default="modernism")
    
    tracker = ArtisticEvolutionTracker()
    
    with Progress(SpinnerColumn(), TextColumn("Analyzing...")) as progress:
        task = progress.add_task("", total=None)
        analysis = tracker.analyze_movement(art_form, movement)
    
    console.print(Panel(analysis, title=f"Artistic Analysis: {movement}"))


def behavioral_analysis():
    practice = Prompt.ask("Social practice", default="marriage customs")
    regions = Prompt.ask("Regions (comma-separated)", default="Western Europe,East Asia")
    regions_list = [r.strip() for r in regions.split(",")]
    
    analyzer = BehavioralPatternAnalyzer()
    
    with Progress(SpinnerColumn(), TextColumn("Analyzing...")) as progress:
        task = progress.add_task("", total=None)
        analysis = analyzer.analyze_social_practice(practice, regions_list)
    
    console.print(Panel(analysis, title=f"Behavioral Analysis: {practice}"))


def diffusion_mapping():
    trait = Prompt.ask("Cultural trait", default="coffee drinking culture")
    origin = Prompt.ask("Origin", default="Ethiopia/Arabian Peninsula")
    
    mapper = CulturalDiffusionMapper()
    
    with Progress(SpinnerColumn(), TextColumn("Mapping diffusion...")) as progress:
        task = progress.add_task("", total=None)
        mapping = mapper.trace_diffusion(trait, origin)
    
    console.print(Panel(mapping, title=f"Diffusion Map: {trait}"))


def cross_cultural():
    culture1 = Prompt.ask("Culture 1", default="Japanese")
    culture2 = Prompt.ask("Culture 2", default="American")
    dimension = Prompt.ask("Dimension to compare", default="work-life balance attitudes")
    
    comparator = CrossCulturalComparator()
    
    with Progress(SpinnerColumn(), TextColumn("Comparing...")) as progress:
        task = progress.add_task("", total=None)
        comparison = comparator.compare_cultures(culture1, culture2, dimension)
    
    console.print(Panel(comparison, title=f"Cross-Cultural Comparison"))


def find_universals():
    domain = Prompt.ask("Domain", default="music")
    
    comparator = CrossCulturalComparator()
    
    with Progress(SpinnerColumn(), TextColumn("Finding universals...")) as progress:
        task = progress.add_task("", total=None)
        universals = comparator.find_universals(domain)
    
    console.print(Panel(universals, title=f"Cultural Universals: {domain}"))


def value_shift():
    value = Prompt.ask("Value to analyze", default="individualism")
    region = Prompt.ask("Region", default="Western Europe")
    timeframe = Prompt.ask("Timeframe", default="1950-present")
    
    analyzer = BehavioralPatternAnalyzer()
    
    with Progress(SpinnerColumn(), TextColumn("Analyzing...")) as progress:
        task = progress.add_task("", total=None)
        analysis = analyzer.analyze_value_shift(value, region, timeframe)
    
    console.print(Panel(analysis, title=f"Value Shift: {value}"))


def generate_report():
    topic = Prompt.ask("Report topic", default="Digital culture and social media")
    scope = Prompt.ask("Geographic scope", default="Global")
    period = Prompt.ask("Time period", default="2000-present")
    
    reporter = CulturalEvolutionReporter()
    
    with Progress(SpinnerColumn(), TextColumn("Generating report...")) as progress:
        task = progress.add_task("", total=None)
        report = reporter.generate_report(topic, scope, period)
    
    console.print(Panel(report, title="Cultural Evolution Report"))
    
    if Confirm.ask("Save report?"):
        filename = f"cultural_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
        Path(filename).write_text(report)
        console.print(f"[green]Saved to {filename}[/green]")


def main():
    show_banner()
    
    try:
        ollama.list()
    except Exception:
        console.print("[red]Error: Ollama not running. Start with: ollama serve[/red]")
        sys.exit(1)
    
    while True:
        show_menu()
        choice = Prompt.ask("\nSelect option", default="0")
        
        actions = {
            "1": linguistic_evolution, "2": artistic_analysis, "3": behavioral_analysis,
            "4": diffusion_mapping, "5": cross_cultural, "6": find_universals,
            "7": value_shift, "8": generate_report
        }
        
        if choice == "0":
            console.print("[yellow]Culture evolves! 🌍[/yellow]")
            break
        elif choice in actions:
            actions[choice]()
        else:
            console.print("[red]Invalid option[/red]")
        
        console.print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    main()
