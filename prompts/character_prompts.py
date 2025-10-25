CHARACTER_SHEET_TEMPLATE = """
Create a character design reference sheet showing:
- Full body view (front, side, back angles)
- Close-up face views showing different expressions: happy, sad, angry, surprised, neutral
- Different poses and gestures
- Consistent style and proportions across all views

Character details:
{character_description}

Art style: {art_style}
Background: white or light gray, clean and professional
Layout: organized reference sheet format with clear labels
Quality: high detail, consistent proportions, professional character design
"""

VIETNAMESE_CHARACTERS = {
    "girl_12yo_student": """
Vietnamese girl, 12 years old, student:
Physical appearance:
- Face: Round face, gentle features, warm smile
- Eyes: Brown eyes, bright and curious expression
- Hair: Black straight hair in ponytail with red ribbon
- Height: 1.45m, slim and healthy build
- Skin: Light brown, typical Vietnamese complexion

Clothing:
- Blue school uniform (white shirt, blue skirt)
- White socks, black shoes
- Small blue backpack with cute keychain

Personality traits (visible in expressions):
- Curious and intelligent (wide-eyed wonder)
- Cheerful and optimistic (bright smile)
- Respectful (polite posture)
- Energetic (dynamic poses)

Additional details:
- Small mole under right eye
- Slight dimples when smiling
- Clean, well-groomed appearance
""",

    "grandpa_70yo_traditional": """
Vietnamese elderly man, 70 years old, wise storyteller:
Physical appearance:
- Face: Wrinkled with kind, warm smile, wisdom in eyes
- Eyes: Brown eyes behind round wire-frame glasses
- Hair: Short gray hair, neatly combed
- Height: 1.65m, slightly hunched posture
- Build: Slim, elder frame with gentle presence

Clothing:
- Traditional Vietnamese ao dai (light blue or white)
- Brown traditional trousers underneath
- Simple wooden cane with carved handle
- Traditional conical hat (nón lá) when outdoors

Personality traits (visible in expressions):
- Wise and thoughtful (contemplative gaze)
- Kind and gentle (warm smile)
- Patient and calm (relaxed posture)
- Storyteller (animated hand gestures)

Additional details:
- Slight beard, well-trimmed
- Age spots on hands
- Always carries small notebook and pen
- Moves slowly but steadily
""",

    "young_adult_tech": """
Vietnamese young adult, 22 years old, tech enthusiast:
Physical appearance:
- Face: Oval face, modern style, confident expression
- Eyes: Brown eyes with determined gaze
- Hair: Short modern haircut, slightly styled
- Height: 1.70m, fit and active build
- Style: Contemporary Vietnamese urban youth

Clothing:
- Casual modern outfit (t-shirt, jeans)
- Hoodie with tech logo
- Sneakers, smartwatch
- Backpack with laptop

Personality traits:
- Innovative and creative
- Confident and ambitious
- Tech-savvy and modern
- Friendly and approachable

Additional details:
- Wears blue-light glasses when working
- Always has smartphone and earbuds
- Energetic and purposeful movement
"""
}

SCENE_CONTINUATION_TEMPLATE = """
[IMPORTANT: Character appearance already established in previous image. DO NOT describe character's physical features again.]

Scene description:
{scene_description}

Action:
{action}

Setting/Environment:
{setting}

Camera angle: {camera_angle}
Lighting: {lighting}
Mood/Atmosphere: {mood}

Art style: {art_style}
Composition: clean, professional, no text or speech bubbles
Quality: high detail, consistent with previous images
"""

CONSISTENT_CHARACTER_EXAMPLES = {
    "walking_street": {
        "scene_description": "Character walking down a Vietnamese street in the morning",
        "action": "Walking confidently, looking around with curiosity",
        "setting": "Hanoi old quarter, red flags hanging, traditional shop houses, morning sunlight",
        "camera_angle": "Medium shot, slightly low angle, following from behind",
        "lighting": "Warm morning sunlight, soft shadows, golden hour feel",
        "mood": "Peaceful, nostalgic, patriotic",
        "art_style": "Anime/comic style, vibrant colors, cel-shading"
    },
    
    "talking_conversation": {
        "scene_description": "Two characters having a conversation",
        "action": "Engaged in animated discussion, hand gestures, expressive faces",
        "setting": "Under a big tree in park, benches, Vietnamese flags in background",
        "camera_angle": "Medium two-shot, eye-level, facing both characters",
        "lighting": "Dappled sunlight through leaves, warm and inviting",
        "mood": "Warm, friendly, meaningful conversation",
        "art_style": "Anime/comic style, soft colors, emotional depth"
    },
    
    "historical_moment": {
        "scene_description": "Characters witnessing historical commemoration",
        "action": "Standing respectfully, solemn expressions, hand over heart",
        "setting": "Ba Dinh Square, crowds in background, Ho Chi Minh Mausoleum visible",
        "camera_angle": "Wide shot showing characters and monument, low angle for grandeur",
        "lighting": "Bright daylight, clear sky, dramatic clouds",
        "mood": "Solemn, patriotic, emotional, respectful",
        "art_style": "Semi-realistic, detailed, cinematic quality"
    }
}

ART_STYLES = {
    "anime": "anime style, cel-shading, bold outlines, vibrant colors, expressive faces, dynamic poses",
    "comic": "comic book style, clear linework, flat colors with shading, panel-ready composition",
    "semi_realistic": "semi-realistic art, detailed features, natural proportions, subtle stylization",
    "watercolor": "watercolor painting style, soft edges, flowing colors, artistic interpretation",
    "manga": "manga style, black and white with screentones, dramatic expressions, speed lines",
    "children_book": "children's book illustration, friendly and approachable, warm colors, simple but expressive"
}

def create_character_sheet_prompt(character_key, art_style="anime"):
    character_desc = VIETNAMESE_CHARACTERS.get(character_key, VIETNAMESE_CHARACTERS["girl_12yo_student"])
    style = ART_STYLES.get(art_style, ART_STYLES["anime"])
    
    return CHARACTER_SHEET_TEMPLATE.format(
        character_description=character_desc,
        art_style=style
    )

def create_scene_prompt(scene_key, art_style="anime"):
    scene = CONSISTENT_CHARACTER_EXAMPLES.get(scene_key, CONSISTENT_CHARACTER_EXAMPLES["walking_street"])
    style = ART_STYLES.get(art_style, ART_STYLES["anime"])
    
    return SCENE_CONTINUATION_TEMPLATE.format(
        scene_description=scene["scene_description"],
        action=scene["action"],
        setting=scene["setting"],
        camera_angle=scene["camera_angle"],
        lighting=scene["lighting"],
        mood=scene["mood"],
        art_style=style
    )

if __name__ == "__main__":
    print("=== CHARACTER SHEET PROMPT ===\n")
    print(create_character_sheet_prompt("girl_12yo_student"))
    
    print("\n\n=== SCENE PROMPT ===\n")
    print(create_scene_prompt("walking_street"))

