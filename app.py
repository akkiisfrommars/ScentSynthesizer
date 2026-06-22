from flask import Flask, request, jsonify, render_template
import random

app = Flask(__name__)

# Mock AI model for scent generation
def generate_scent_description(text):
    if not text:
        return "A neutral, unformed scent."
    
    adjectives = [
        "ethereal", "grounding", "vibrant", "subtle", "intense", "woody", "floral", "spicy", "citrusy", "earthy", "aquatic", "musky", "sweet", "bitter", "pungent", "fresh", "warm", "cool", "metallic", "leathery", "smoky", "herbal", "fruity", "resinous", "camphorous", "minty", "vanillic", "almondy", "powdery", "ozonic", "green"
    ]
    nouns = [
        "essence", "aroma", "fragrance", "bouquet", "note", "undertone", "hue", "whisper", "cloud", "mist", "wave", "trail", "bloom", "root", "spark", "shadow", "echo", "memory", "dream", "vision"
    ]
    verbs = [
        "evokes", "suggests", "hints at", "carries", "unfolds", "blends with", "contrasts with", "lingers", "emerges from", "dissipates into"
    ]

    words = text.lower().split()
    
    # Basic sentiment analysis to influence scent profile
    positive_words = ["happy", "joy", "love", "bright", "warm", "sun", "summer", "bloom"]
    negative_words = ["sad", "dark", "cold", "winter", "storm", "fear", "anxiety"]

    sentiment_score = 0
    for word in words:
        if word in positive_words:
            sentiment_score += 1
        elif word in negative_words:
            sentiment_score -= 1

    # Determine dominant scent characteristics based on sentiment and input text
    primary_adj = random.choice(adjectives)
    secondary_adj = random.choice(adjectives)
    primary_noun = random.choice(nouns)
    verb = random.choice(verbs)

    if sentiment_score > 0:
        primary_adj = random.choice([a for a in adjectives if a in ["bright", "warm", "floral", "citrusy", "sweet", "fresh", "fruity", "vanillic", "powdery", "green"]])
        primary_noun = random.choice([n for n in nouns if n in ["bloom", "spark", "dream", "essence", "aroma", "fragrance", "bouquet", "cloud", "mist", "wave", "trail", "vision"]])
    elif sentiment_score < 0:
        primary_adj = random.choice([a for a in adjectives if a in ["dark", "cold", "woody", "earthy", "musky", "smoky", "bitter", "pungent", "camphorous", "minty", "metallic", "leathery", "shadow", "echo"]])
        primary_noun = random.choice([n for n in nouns if n in ["root", "shadow", "echo", "memory", "vision", "undertone", "note", "cloud", "mist", "wave", "trail"]])

    # Incorporate keywords from input text if they seem relevant (simple check)
    relevant_keywords = [word for word in words if word in adjectives + nouns + verbs]
    if relevant_keywords:
        primary_adj = random.choice(relevant_keywords) if random.random() > 0.5 else primary_adj
        primary_noun = random.choice(relevant_keywords) if random.random() > 0.5 else primary_noun

    description = f"The scent is {primary_adj} and {secondary_adj}. It {verb} a {primary_noun} of {random.choice(words) if words else 'abstract'} and {random.choice(adjectives)} {random.choice(nouns)}."
    
    return description

# Mock intensity mapping
def map_intensity(description, intensity_level):
    intensity_map = {
        "low": 0.3,
        "medium": 0.6,
        "high": 1.0
    }
    
    base_intensity = intensity_map.get(intensity_level.lower(), 0.6) # Default to medium
    
    # Simple adjustment based on description length (longer might imply more complexity/intensity)
    description_length_factor = min(len(description) / 100.0, 1.5) # Cap at 1.5
    
    final_intensity = min(base_intensity * description_length_factor, 1.0) # Ensure intensity doesn't exceed 1.0
    
    return f"{description} (Intensity: {final_intensity:.2f})"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/synthesize', methods=['POST'])
def synthesize():
    data = request.get_json()
    user_text = data.get('text', '')
    intensity = data.get('intensity', 'medium')
    
    scent_description = generate_scent_description(user_text)
    final_scent_output = map_intensity(scent_description, intensity)
    
    return jsonify({
        'scent_description': scent_description,
        'full_output': final_scent_output
    })

if __name__ == '__main__':
    app.run(debug=True)
