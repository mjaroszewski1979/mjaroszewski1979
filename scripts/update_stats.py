import os
import json
import urllib.request
from datetime import datetime

USERNAME = "mjaroszewski1979"
TOKEN = os.environ.get("GITHUB_TOKEN")

if not TOKEN:
    raise ValueError("Brak zmiennej środowiskowej GITHUB_TOKEN.")

GRAPHQL_URL = "https://api.github.com/graphql"

def run_query(query, variables=None):
    payload = json.dumps({"query": query, "variables": variables or {}}).encode("utf-8")
    req = urllib.request.Request(
        GRAPHQL_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "GitHub-Stats-Updater"
        }
    )
    with urllib.request.urlopen(req) as response:
        res = json.loads(response.read().decode("utf-8"))
        if "errors" in res:
            raise Exception(f"Błąd GraphQL: {res['errors']}")
        return res["data"]

def fetch_data():
    query = """
    query($login: String!) {
      user(login: $login) {
        createdAt
        repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
          totalCount
          nodes {
            languages(first: 5, orderBy: {field: SIZE, direction: DESC}) {
              edges {
                size
                node {
                  name
                }
              }
            }
          }
        }
        contributionsCollection {
          contributionCalendar {
            totalContributions
            weeks {
              contributionDays {
                date
                contributionCount
              }
            }
          }
        }
      }
    }
    """
    return run_query(query, {"login": USERNAME})

def fetch_yearly_contributions(start_year, current_year):
    total = 0
    for year in range(start_year, current_year + 1):
        from_date = f"{year}-01-01T00:00:00Z"
        to_date = f"{year}-12-31T23:59:59Z"
        query = """
        query($login: String!, $from: DateTime!, $to: DateTime!) {
          user(login: $login) {
            contributionsCollection(from: $from, to: $to) {
              contributionCalendar {
                totalContributions
              }
            }
          }
        }
        """
        data = run_query(query, {"login": USERNAME, "from": from_date, "to": to_date})
        total += data["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    return total

def calculate_streaks(days):
    days = sorted(days, key=lambda d: d["date"])
    
    # Najdłuższy streak w historii (longest streak)
    longest = 0
    current_run = 0
    for day in days:
        if day["contributionCount"] > 0:
            current_run += 1
            if current_run > longest:
                longest = current_run
        else:
            current_run = 0
            
    # Bieżący streak (current streak)
    today_str = datetime.now().strftime("%Y-%m-%d")
    reversed_days = list(reversed(days))
    
    # Usuwamy przyszłe dni z kalendarza, jeśli istnieją
    reversed_days = [d for d in reversed_days if d["date"] <= today_str]
    
    current_streak = 0
    streak_start_date = None
    
    if reversed_days:
        idx = 0
        # Jeśli dzisiaj jeszcze nic nie zakomitowano, sprawdzamy od wczoraj
        if reversed_days[0]["contributionCount"] == 0:
            idx = 1
            
        while idx < len(reversed_days) and reversed_days[idx]["contributionCount"] > 0:
            current_streak += 1
            streak_start_date = reversed_days[idx]["date"]
            idx += 1

    sub_text = "start new streak"
    if current_streak > 0 and streak_start_date:
        d_obj = datetime.strptime(streak_start_date, "%Y-%m-%d")
        sub_text = f"since {d_obj.strftime('%d %b')}"
        
    return current_streak, sub_text, longest

def main():
    data = fetch_data()
    user = data["user"]
    
    # 1. Daty
    created_at = user["createdAt"]
    start_year = datetime.strptime(created_at, "%Y-%m-%dT%H:%M:%SZ").year
    current_year = datetime.now().year
    
    # 2. Wkłady w ostatnim roku
    calendar = user["contributionsCollection"]["contributionCalendar"]
    contributions_year = calendar["totalContributions"]
    
    # 3. Płaski zbiór dni do wyliczenia serii (streak)
    days = []
    for week in calendar["weeks"]:
        for day in week["contributionDays"]:
            days.append(day)
            
    current_streak, streak_sub, longest_streak = calculate_streaks(days)
    
    # 4. Wkłady od początku istnienia konta
    total_contributions_all_time = fetch_yearly_contributions(start_year, current_year)
    
    # 5. Liczba publicznych repozytoriów
    repos_count = user["repositories"]["totalCount"]
    
    # 6. Najczęściej używane języki (agregacja rozmiaru kodu w bajtach)
    lang_sizes = {}
    for repo in user["repositories"]["nodes"]:
        for edge in repo["languages"]["edges"]:
            name = edge["node"]["name"]
            size = edge["size"]
            lang_sizes[name] = lang_sizes.get(name, 0) + size
            
    sorted_langs = sorted(lang_sizes.items(), key=lambda x: x[1], reverse=True)
    top_langs = [name for name, _ in sorted_langs[:4]]
    top_languages_str = " · ".join(top_langs) if top_langs else "Python · TypeScript · SQL"
    
    # 7. Formatowanie daty aktualizacji
    update_date = datetime.now().strftime("%d %b %Y")
    
    # Wczytanie szablonu i podmiana zmiennych
    template_path = os.path.join(os.path.dirname(__file__), "template.svg")
    output_path = os.path.join(os.path.dirname(__file__), "..", "github-stats.svg")
    
    with open(template_path, "r", encoding="utf-8") as f:
        svg_content = f.read()
        
    replacements = {
        "{{CONTRIBUTIONS_YEAR}}": f"{contributions_year:,}".replace(",", " "),
        "{{CURRENT_STREAK}}": f"{current_streak} days",
        "{{CURRENT_STREAK_SUB}}": streak_sub,
        "{{LONGEST_STREAK}}": f"{longest_streak} days",
        "{{CONTRIBUTIONS_ALL_TIME}}": f"{total_contributions_all_time:,}".replace(",", " "),
        "{{SINCE_YEAR}}": str(start_year),
        "{{PUBLIC_REPOS}}": str(repos_count),
        "{{TOP_LANGUAGES}}": top_languages_str,
        "{{UPDATE_DATE}}": update_date
    }
    
    for key, value in replacements.items():
        svg_content = svg_content.replace(key, value)
        
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(svg_content)
        
    print(f"Pomyślnie zaktualizowano {output_path} z datą {update_date}")

if __name__ == "__main__":
    main()