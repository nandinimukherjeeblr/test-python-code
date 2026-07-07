"""Career guidance based on birth details, sun sign, and moon sign."""

import math
from datetime import datetime

ZODIAC_SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces",
]

# Common birth places mapped to UTC offset in hours (approximate standard time).
LOCATION_UTC_OFFSETS = {
    "bangalore": 5.5, "bengaluru": 5.5, "mumbai": 5.5, "delhi": 5.5,
    "new delhi": 5.5, "chennai": 5.5, "kolkata": 5.5, "hyderabad": 5.5,
    "pune": 5.5, "london": 0, "paris": 1, "berlin": 1, "dubai": 4,
    "singapore": 8, "sydney": 10, "tokyo": 9, "new york": -5,
    "los angeles": -8, "chicago": -6, "toronto": -5,
}

SUN_SIGN_WINDOWS = [
    ((3, 21), (4, 19), "Aries"),
    ((4, 20), (5, 20), "Taurus"),
    ((5, 21), (6, 20), "Gemini"),
    ((6, 21), (7, 22), "Cancer"),
    ((7, 23), (8, 22), "Leo"),
    ((8, 23), (9, 22), "Virgo"),
    ((9, 23), (10, 22), "Libra"),
    ((10, 23), (11, 21), "Scorpio"),
    ((11, 22), (12, 21), "Sagittarius"),
    ((12, 22), (12, 31), "Capricorn"),
    ((1, 1), (1, 19), "Capricorn"),
    ((1, 20), (2, 18), "Aquarius"),
    ((2, 19), (3, 20), "Pisces"),
]

CAREER_THEMES = {
    "Aries": "leadership roles, entrepreneurship, and fast-moving projects",
    "Taurus": "finance, design, operations, and steady long-term growth",
    "Gemini": "communication, consulting, media, and multi-skill careers",
    "Cancer": "people-focused work, healthcare, education, and nurturing teams",
    "Leo": "management, creative direction, public-facing leadership",
    "Virgo": "analysis, quality control, research, and process improvement",
    "Libra": "partnerships, diplomacy, law, and client relationship roles",
    "Scorpio": "strategy, investigation, transformation, and specialist depth",
    "Sagittarius": "international exposure, teaching, travel, and expansion",
    "Capricorn": "structured advancement, governance, and executive responsibility",
    "Aquarius": "innovation, technology, social impact, and unconventional paths",
    "Pisces": "creative fields, counseling, healing arts, and intuitive problem-solving",
}

MOON_CAREER_MODIFIERS = {
    "Aries": "Take bold initiatives when opportunities appear.",
    "Taurus": "Prioritize stability and negotiate compensation carefully.",
    "Gemini": "Network actively and keep learning new tools.",
    "Cancer": "Choose workplaces that value emotional safety and trust.",
    "Leo": "Seek visibility for your contributions and mentor others.",
    "Virgo": "Refine your craft and document measurable achievements.",
    "Libra": "Collaborate across teams and build balanced partnerships.",
    "Scorpio": "Focus on high-impact assignments and deep expertise.",
    "Sagittarius": "Explore roles with growth, travel, or global scope.",
    "Capricorn": "Set disciplined goals and pursue formal recognition.",
    "Aquarius": "Experiment with modern methods and future-focused ideas.",
    "Pisces": "Follow intuition while grounding plans with clear milestones.",
}

QUARTERLY_OUTLOOK = {
    "Q3 2026": "A strong quarter for refining your professional direction and building credibility.",
    "Q4 2026": "Year-end reviews favor consistency; showcase completed milestones.",
    "Q1 2027": "New learning opportunities and skill upgrades open better roles.",
    "Q2 2027": "Collaboration peaks; team projects can accelerate your visibility.",
    "Q3 2027": "Strategic decisions matter; choose quality over quantity in commitments.",
    "Q4 2027": "A closing phase for consolidation, promotion potential, and long-term planning.",
}

SUN_ACTION_ITEMS = {
    "Aries": [
        "Volunteer to lead one high-visibility project in the next 90 days.",
        "Set a 6-month goal for a promotion, raise, or role change and review progress monthly.",
        "Practice delegating routine tasks so you can focus on strategic decisions.",
    ],
    "Taurus": [
        "Build a financial plan for upskilling, including course fees and time blocks.",
        "Document process improvements you have made and quantify their business impact.",
        "Strengthen relationships with one mentor and one sponsor inside your organization.",
    ],
    "Gemini": [
        "Publish one article, post, or presentation each month to showcase your expertise.",
        "Learn one in-demand tool or certification aligned with your target role.",
        "Schedule two informational interviews per quarter with professionals in your field.",
    ],
    "Cancer": [
        "Seek feedback from trusted colleagues on your team leadership style.",
        "Create a support network of peers you can consult during workplace challenges.",
        "Propose one initiative that improves team morale, onboarding, or well-being.",
    ],
    "Leo": [
        "Present your key achievements in the next performance review with clear metrics.",
        "Mentor a junior colleague and track the outcomes of that guidance.",
        "Take on a public-facing responsibility such as client demos, talks, or workshops.",
    ],
    "Virgo": [
        "Maintain a portfolio of completed work with before-and-after results.",
        "Automate or streamline one repetitive workflow to save time each week.",
        "Earn a certification that validates your specialist skills by end of 2027.",
    ],
    "Libra": [
        "Facilitate a cross-functional project that requires negotiation and alignment.",
        "Improve your professional profile on LinkedIn with recommendations and project highlights.",
        "Resolve one long-standing workplace conflict through structured, fair dialogue.",
    ],
    "Scorpio": [
        "Deepen expertise in one niche area and become the go-to person for it.",
        "Conduct a personal SWOT analysis and act on the top two growth opportunities.",
        "Build trust by delivering one complex assignment with full confidentiality and care.",
    ],
    "Sagittarius": [
        "Apply for roles, projects, or conferences that expand your geographic or cultural exposure.",
        "Teach a workshop or brown-bag session on a topic you know well.",
        "Set a learning goal for a foreign language, market, or industry outside your comfort zone.",
    ],
    "Capricorn": [
        "Create a 18-month career roadmap with milestones for skills, title, and compensation.",
        "Ask your manager for a clear path to the next level and required competencies.",
        "Track weekly accomplishments in a brag document for review cycles.",
    ],
    "Aquarius": [
        "Pilot an innovative idea with a small proof-of-concept before scaling it.",
        "Join a professional community focused on emerging technology or social impact.",
        "Pair creative thinking with data by measuring results of your experiments.",
    ],
    "Pisces": [
        "Balance creative projects with deadlines by using a weekly priority list.",
        "Seek roles or side projects that connect your work to a meaningful mission.",
        "Practice setting boundaries so empathy at work does not lead to burnout.",
    ],
}

MOON_ACTION_ITEMS = {
    "Aries": [
        "Say yes to one stretch assignment that feels slightly outside your comfort zone.",
        "Use a 10-minute daily planning ritual to channel impulsive energy productively.",
    ],
    "Taurus": [
        "Renegotiate one contract, salary component, or project scope before accepting changes.",
        "Invest consistently in one long-term skill rather than chasing short-term trends.",
    ],
    "Gemini": [
        "Block two hours per week for uninterrupted learning or writing.",
        "Follow up within 48 hours after every networking conversation.",
    ],
    "Cancer": [
        "Choose teams and managers who demonstrate psychological safety in practice.",
        "Schedule regular check-ins with a trusted colleague for candid career feedback.",
    ],
    "Leo": [
        "Share credit publicly when your team succeeds to build loyalty and influence.",
        "Prepare three success stories using the STAR method for interviews and reviews.",
    ],
    "Virgo": [
        "Review your work weekly and capture lessons learned in a personal knowledge base.",
        "Ask for specific, actionable feedback instead of general praise.",
    ],
    "Libra": [
        "Practice saying no to projects that overload you and harm work-life balance.",
        "Build alliances with stakeholders before you need their support.",
    ],
    "Scorpio": [
        "Commit to finishing one deep-work project without context switching.",
        "Identify one skill gap that blocks your next role and close it within six months.",
    ],
    "Sagittarius": [
        "Set a travel, relocation, or remote-work goal that supports career growth.",
        "Translate big ideas into a one-page plan with owners, dates, and success metrics.",
    ],
    "Capricorn": [
        "Break large ambitions into quarterly OKRs you review with your manager.",
        "Pursue formal recognition such as awards, certifications, or board memberships.",
    ],
    "Aquarius": [
        "Test unconventional approaches on a small scale before advocating org-wide change.",
        "Collaborate with diverse teams to challenge your assumptions and broaden perspective.",
    ],
    "Pisces": [
        "Pair intuitive career choices with a 30-day trial period and clear evaluation criteria.",
        "Protect focus time by turning off non-essential notifications during deep work.",
    ],
}

UNIVERSAL_ACTION_ITEMS = [
    "Update your resume and LinkedIn profile to highlight your impact as a {title} in {domain}.",
    "Identify three target roles for 2027 that build on your {years} years of experience.",
    "Schedule a quarterly career check-in to assess progress toward your next step beyond {title}.",
    "Expand your {domain} network by attending one industry event or meetup every two months.",
    "Ask your manager which single skill would most accelerate growth from {title} to your next role.",
]

EXPERIENCE_ACTION_ITEMS = {
    "entry": [
        "Build a 90-day learning plan for the core skills expected of a {title} in {domain}.",
        "Find a mentor in {domain} who is 3-5 years ahead of you and meet with them monthly.",
        "Volunteer for one cross-team task in {domain} to understand how your role fits the bigger picture.",
    ],
    "mid": [
        "Define the next title you want after {title} and list the gaps between your current and target role.",
        "Lead one end-to-end initiative in {domain} that you can present as a case study by end of 2027.",
        "Strengthen your professional brand by sharing one insight from your {domain} work each month.",
    ],
    "senior": [
        "Mentor at least one junior professional in {domain} while continuing to deepen your own expertise.",
        "Influence strategy in {domain} by proposing one improvement with estimated business impact.",
        "Position yourself for director-level or principal roles by owning outcomes, not just deliverables.",
    ],
    "executive": [
        "Shape the long-term direction of {domain} in your organization through vision and stakeholder alignment.",
        "Develop successors for key responsibilities so your team can scale beyond your direct involvement.",
        "Explore advisory, board, or thought-leadership opportunities that extend your influence in {domain}.",
    ],
}

DOMAIN_KEYWORDS = {
    "technology": ["technology", "tech", "software", "it", "developer", "engineering", "data", "ai", "cloud"],
    "finance": ["finance", "banking", "accounting", "fintech", "investment"],
    "healthcare": ["healthcare", "health", "medical", "pharma", "clinical", "hospital"],
    "education": ["education", "teaching", "academic", "university", "school", "learning"],
    "marketing": ["marketing", "sales", "advertising", "brand", "growth", "digital marketing"],
    "legal": ["legal", "law", "compliance", "regulatory"],
    "creative": ["creative", "design", "media", "content", "writing", "arts"],
    "operations": ["operations", "supply chain", "logistics", "manufacturing", "hr", "human resources"],
}

DOMAIN_ACTION_ITEMS = {
    "technology": [
        "Contribute to one visible {domain} deliverable, such as a feature launch, automation, or reliability win.",
        "Stay current with one emerging tool or framework relevant to your work as a {title}.",
    ],
    "finance": [
        "Strengthen your ability to connect {domain} analysis to business decisions leadership cares about.",
        "Practice presenting financial insights clearly to non-finance stakeholders.",
    ],
    "healthcare": [
        "Stay updated on regulations and quality standards affecting your work in {domain}.",
        "Focus on patient outcomes, safety, or service quality metrics in your next performance narrative.",
    ],
    "education": [
        "Pilot one improvement in curriculum, learner engagement, or instructional design within {domain}.",
        "Collect feedback from learners or peers to refine your approach as a {title}.",
    ],
    "marketing": [
        "Track campaign or pipeline metrics tied to your work and use them in your next review.",
        "Test one new channel, message, or audience segment in {domain} with a clear success metric.",
    ],
    "legal": [
        "Build a repository of precedents, templates, or guidance that helps your team move faster.",
        "Partner early with business teams in {domain} so legal input shapes decisions, not just reviews them.",
    ],
    "creative": [
        "Curate a portfolio of your best {domain} work with context on goals, process, and results.",
        "Seek feedback from both creative peers and business stakeholders to balance craft with impact.",
    ],
    "operations": [
        "Identify one bottleneck in {domain} processes and lead a measurable efficiency improvement.",
        "Document standard operating practices so your team can deliver consistently as a {title}.",
    ],
}


def parse_years_of_experience(text):
    """Parse years of experience as a non-negative number."""
    try:
        years = float(text)
    except ValueError as exc:
        raise ValueError("Years of experience must be a number.") from exc

    if years < 0:
        raise ValueError("Years of experience cannot be negative.")

    return years


def get_experience_level(years):
    """Map years of experience to a career stage."""
    if years < 3:
        return "entry"
    if years < 8:
        return "mid"
    if years < 15:
        return "senior"
    return "executive"


def normalize_domain(domain):
    """Match free-text domain input to a known category when possible."""
    domain_lower = domain.strip().lower()
    for category, keywords in DOMAIN_KEYWORDS.items():
        if any(keyword in domain_lower for keyword in keywords):
            return category
    return domain.strip()


def format_years(years):
    """Format years of experience for display."""
    if years == int(years):
        return str(int(years))
    return f"{years:.1f}"


def build_career_context(years, title, domain):
    """Build a reusable context dictionary for personalized guidance."""
    return {
        "years": years,
        "years_label": format_years(years),
        "title": title.strip(),
        "domain": domain.strip(),
        "domain_category": normalize_domain(domain),
        "experience_level": get_experience_level(years),
    }


def personalize_text(template, career_context):
    """Fill suggestion templates with the user's career details when placeholders exist."""
    if "{" not in template:
        return template

    return template.format(
        title=career_context["title"],
        domain=career_context["domain"],
        years=career_context["years_label"],
        experience_level=career_context["experience_level"],
    )


def prompt_for_input(prompt):
    """Prompt until the user provides non-empty input."""
    while True:
        try:
            value = input(prompt).strip()
        except EOFError:
            print("\nInput required. Please run this script in an interactive terminal.")
            raise SystemExit(1) from None
        if value:
            return value
        print("Input cannot be empty. Please try again.")


def parse_date(date_text):
    """Parse date of birth in dd/mm/yyyy format."""
    try:
        return datetime.strptime(date_text, "%d/%m/%Y")
    except ValueError as exc:
        raise ValueError("Date of birth must be in dd/mm/yyyy format.") from exc


def parse_time(time_text):
    """Parse time of birth in HH:MM (24-hour) format."""
    for fmt in ("%H:%M", "%H:%M:%S"):
        try:
            parsed = datetime.strptime(time_text, fmt)
            return parsed.hour, parsed.minute
        except ValueError:
            continue
    raise ValueError("Time of birth must be in HH:MM (24-hour) format.")


def get_utc_offset_hours(place):
    """Return UTC offset for a known place; default to UTC if unknown."""
    key = place.strip().lower()
    if key in LOCATION_UTC_OFFSETS:
        return LOCATION_UTC_OFFSETS[key]

    print(
        f"Note: Time zone for '{place}' is not in the built-in list. "
        "Using UTC for moon sign calculation."
    )
    return 0


def julian_day(year, month, day, hour, minute):
    """Calculate Julian Day Number for the given date and time."""
    if month <= 2:
        year -= 1
        month += 12

    century_term = year // 100
    leap_correction = 2 - century_term + century_term // 4
    day_fraction = (hour + minute / 60.0) / 24.0

    return (
        int(365.25 * (year + 4716))
        + int(30.6001 * (month + 1))
        + day
        + day_fraction
        + leap_correction
        - 1524.5
    )


def moon_ecliptic_longitude(julian):
    """Approximate the Moon's ecliptic longitude in degrees."""
    centuries = (julian - 2451545.0) / 36525.0

    mean_longitude = 218.3164477 + 481267.88123421 * centuries
    mean_elongation = 297.8501921 + 445267.1114034 * centuries
    sun_mean_anomaly = 357.5291092 + 35999.0502909 * centuries
    moon_mean_anomaly = 134.9633964 + 477198.8675055 * centuries

    elongation = math.radians(mean_elongation)
    sun_anomaly = math.radians(sun_mean_anomaly)
    moon_anomaly = math.radians(moon_mean_anomaly)

    longitude = mean_longitude
    longitude += 6.289 * math.sin(moon_anomaly)
    longitude += 1.274 * math.sin(2 * elongation - moon_anomaly)
    longitude += 0.658 * math.sin(2 * elongation)
    longitude += 0.214 * math.sin(2 * moon_anomaly)
    longitude -= 0.186 * math.sin(sun_anomaly)
    longitude -= 0.114 * math.sin(elongation)

    return longitude % 360


def get_sun_sign(day, month):
    """Return tropical sun sign from day and month."""
    for (start_month, start_day), (end_month, end_day), sign in SUN_SIGN_WINDOWS:
        after_start = (month > start_month) or (month == start_month and day >= start_day)
        before_end = (month < end_month) or (month == end_month and day <= end_day)
        if after_start and before_end:
            return sign
    return "Capricorn"


def get_moon_sign(birth_datetime, utc_offset_hours):
    """Return moon sign using birth datetime and place-based UTC offset."""
    utc_hour = birth_datetime.hour - utc_offset_hours
    utc_minute = birth_datetime.minute

    day_adjust = 0
    while utc_hour < 0:
        utc_hour += 24
        day_adjust -= 1
    while utc_hour >= 24:
        utc_hour -= 24
        day_adjust += 1

    adjusted_day = birth_datetime.day + day_adjust
    adjusted_month = birth_datetime.month
    adjusted_year = birth_datetime.year

    julian = julian_day(
        adjusted_year, adjusted_month, adjusted_day, utc_hour, utc_minute
    )
    moon_longitude = moon_ecliptic_longitude(julian)
    sign_index = int(moon_longitude // 30) % 12
    return ZODIAC_SIGNS[sign_index]


def display_table(data):
    """Display key-value data in a simple tabular format."""
    field_width = max(len(field) for field in data) + 2
    value_width = max(len(str(value)) for value in data.values()) + 2

    separator = "+" + "-" * (field_width + 2) + "+" + "-" * (value_width + 2) + "+"
    print(separator)
    print(f"| {'Field':<{field_width}} | {'Value':<{value_width}} |")
    print(separator)
    for field, value in data.items():
        print(f"| {field:<{field_width}} | {str(value):<{value_width}} |")
    print(separator)


def get_domain_actions(career_context):
    """Return domain-specific actions, with a fallback for unrecognized domains."""
    category = career_context["domain_category"]
    if category in DOMAIN_ACTION_ITEMS:
        return DOMAIN_ACTION_ITEMS[category]

    return [
        "Identify the top three skills in demand for a {title} in {domain} and strengthen one each quarter.",
        "Build relationships with two experienced professionals in {domain} who can guide your next career move.",
    ]


def display_actionable_suggestions(sun_sign, moon_sign, career_context):
    """Display concrete steps the user can take to improve their career trajectory."""
    profile_summary = (
        f"{career_context['years_label']} years as "
        f"{career_context['title']} in {career_context['domain']}"
    )
    print("\nActionable Suggestions to Improve Your Career Trajectory\n")
    print(f"Professional profile: {profile_summary}\n")

    print(f"Based on your experience level ({career_context['experience_level']}):")
    for index, action in enumerate(
        EXPERIENCE_ACTION_ITEMS[career_context["experience_level"]], start=1
    ):
        print(f"  {index}. {personalize_text(action, career_context)}")

    print(f"\nBased on your domain ({career_context['domain']}):")
    for index, action in enumerate(get_domain_actions(career_context), start=1):
        print(f"  {index}. {personalize_text(action, career_context)}")

    print(f"\nBased on your Sun sign ({sun_sign}):")
    for index, action in enumerate(SUN_ACTION_ITEMS[sun_sign], start=1):
        print(f"  {index}. {personalize_text(action, career_context)}")

    print(f"\nBased on your Moon sign ({moon_sign}):")
    for index, action in enumerate(MOON_ACTION_ITEMS[moon_sign], start=1):
        print(f"  {index}. {personalize_text(action, career_context)}")

    print("\nRecommended next steps:")
    for index, action in enumerate(UNIVERSAL_ACTION_ITEMS, start=1):
        print(f"  {index}. {personalize_text(action, career_context)}")


def display_career_predictions(name, sun_sign, moon_sign, career_context):
    """Display career guidance from the current outlook through December 2027."""
    print(f"\nCareer Prediction for {name} (until December 2027)\n")
    print(
        f"Professional context: {career_context['years_label']} years of experience as "
        f"{career_context['title']} in {career_context['domain']}"
    )
    print(f"Core career themes (Sun in {sun_sign}): {CAREER_THEMES[sun_sign]}")
    print(f"Emotional work style (Moon in {moon_sign}): {MOON_CAREER_MODIFIERS[moon_sign]}\n")

    print("Quarterly Outlook:")
    print("-" * 72)
    for quarter, outlook in QUARTERLY_OUTLOOK.items():
        print(f"{quarter}: {outlook}")
    print("-" * 72)
    print(
        f"\nOverall guidance: As a {career_context['title']} in {career_context['domain']}, "
        "blend your sun-sign strengths with your moon-sign instincts. Stay adaptable through "
        "2027, document achievements each quarter, and pursue roles that build on your "
        f"{career_context['years_label']} years of experience."
    )
    display_actionable_suggestions(sun_sign, moon_sign, career_context)


def main():
    print("Welcome to your Career Guidance Reading\n")

    name = prompt_for_input("What is your name? ")

    while True:
        try:
            date_of_birth = parse_date(
                prompt_for_input("What is your date of birth (dd/mm/yyyy)? ")
            )
            break
        except ValueError as error:
            print(error)

    place_of_birth = prompt_for_input("What is your place of birth? ")

    while True:
        try:
            hour, minute = parse_time(
                prompt_for_input("What is your time of birth (HH:MM, 24-hour)? ")
            )
            break
        except ValueError as error:
            print(error)

    print("\nNow tell us about your professional background.\n")

    while True:
        try:
            years_of_experience = parse_years_of_experience(
                prompt_for_input("How many years of professional experience do you have? ")
            )
            break
        except ValueError as error:
            print(error)

    current_title = prompt_for_input("What is your current job title? ")
    domain_of_work = prompt_for_input("What is your domain of work? ")

    birth_datetime = date_of_birth.replace(hour=hour, minute=minute)
    utc_offset = get_utc_offset_hours(place_of_birth)
    career_context = build_career_context(
        years_of_experience, current_title, domain_of_work
    )

    sun_sign = get_sun_sign(date_of_birth.day, date_of_birth.month)
    moon_sign = get_moon_sign(birth_datetime, utc_offset)

    profile = {
        "Name": name,
        "Date of Birth": date_of_birth.strftime("%d/%m/%Y"),
        "Place of Birth": place_of_birth,
        "Time of Birth": f"{hour:02d}:{minute:02d}",
        "Years of Experience": career_context["years_label"],
        "Current Title": career_context["title"],
        "Domain of Work": career_context["domain"],
        "Sun Sign": sun_sign,
        "Moon Sign": moon_sign,
    }

    print("\nYour Astrological Profile:\n")
    display_table(profile)
    display_career_predictions(name, sun_sign, moon_sign, career_context)


if __name__ == "__main__":
    main()
