import os
import base64
import json
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import anthropic
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")

# Load .env from the same folder as app.py
load_dotenv(os.path.join(BASE_DIR, ".env"), override=True)

api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
if not api_key:
    raise RuntimeError("ANTHROPIC_API_KEY not found. Check backend/.env file.")

app = Flask(__name__, static_folder=FRONTEND_DIR, static_url_path="")
CORS(app)

client = anthropic.Anthropic(api_key=api_key)

CAR_MAKES = [
    "Acura", "Alfa Romeo", "Aston Martin", "Audi", "Bentley", "BMW", "Buick",
    "Cadillac", "Chevrolet", "Chrysler", "Dodge", "Ferrari", "Fiat", "Ford",
    "Genesis", "GMC", "Honda", "Hyundai", "Infiniti", "Jaguar", "Jeep", "Kia",
    "Lamborghini", "Land Rover", "Lexus", "Lincoln", "Maserati", "Mazda",
    "McLaren", "Mercedes-Benz", "MINI", "Mitsubishi", "Nissan", "Porsche",
    "Ram", "Rolls-Royce", "Subaru", "Tesla", "Toyota", "Volkswagen", "Volvo"
]


@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.route("/api/makes", methods=["GET"])
def get_makes():
    return jsonify(CAR_MAKES)


@app.route("/api/valuate", methods=["POST"])
def valuate_car():
    try:
        data = request.json or {}
        car_details = data.get("car_details", {})
        images_b64 = data.get("images", [])  # list of {data: base64str, type: mime}

        # Build the message content
        content = []

        # Add images first if provided
        for img in images_b64:
            content.append({
                "type": "image",
                "source": {
                    "type": "base64",
                    "media_type": img.get("type", "image/jpeg"),
                    "data": img["data"]
                }
            })

        # Build a rich text prompt
        prompt = build_valuation_prompt(car_details, len(images_b64))
        content.append({"type": "text", "text": prompt})

        with client.messages.stream(
            model="claude-opus-4-6",
            max_tokens=4096,
            thinking={"type": "adaptive"},
            system="""You are an expert used car appraiser and automotive analyst with 20+ years of experience.
You provide accurate, fair market valuations based on condition assessment, market data, and vehicle history.
Always respond in valid JSON format as specified in the prompt.""",
            messages=[{"role": "user", "content": content}]
        ) as stream:
            response = stream.get_final_message()

        # Extract JSON from response
        result_text = ""
        for block in response.content:
            if block.type == "text":
                result_text = block.text
                break

        # Parse JSON from response
        result = extract_json(result_text)
        return jsonify({"success": True, "valuation": result})

    except anthropic.AuthenticationError:
        return jsonify({"success": False, "error": "Invalid API key. Please check your ANTHROPIC_API_KEY."}), 401
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500


def build_valuation_prompt(details: dict, image_count: int) -> str:
    img_note = (
        f"I have provided {image_count} image(s) of the vehicle for your visual inspection."
        if image_count > 0
        else "No images were provided; base your assessment on the entered details only."
    )

    return f"""Please provide a comprehensive used car valuation report for the following vehicle.

{img_note}

VEHICLE DETAILS:
- Year: {details.get('year', 'Not provided')}
- Make: {details.get('make', 'Not provided')}
- Model: {details.get('model', 'Not provided')}
- Trim/Version: {details.get('trim', 'Not provided')}
- Mileage: {details.get('mileage', 'Not provided')} miles
- Exterior Color: {details.get('exterior_color', 'Not provided')}
- Interior Color: {details.get('interior_color', 'Not provided')}
- Transmission: {details.get('transmission', 'Not provided')}
- Drivetrain: {details.get('drivetrain', 'Not provided')}
- Engine: {details.get('engine', 'Not provided')}
- Fuel Type: {details.get('fuel_type', 'Not provided')}
- Number of Previous Owners: {details.get('owners', 'Not provided')}
- Overall Condition: {details.get('condition', 'Not provided')}
- Accident History: {details.get('accident_history', 'None')}
- Service History: {details.get('service_history', 'Not provided')}

DAMAGE ASSESSMENT:
- Body Damage: {details.get('damage_body', 'None')}
- Mechanical Damage: {details.get('damage_mechanical', 'None')}
- Interior Damage: {details.get('damage_interior', 'None')}
- Rust/Corrosion: {details.get('rust', 'None')}

MECHANICAL CONDITION:
- Wheel Alignment: {details.get('wheel_alignment', 'Not provided')}
- Tire Condition: {details.get('tire_condition', 'Not provided')}
- Brake Condition: {details.get('brake_condition', 'Not provided')}
- Engine Condition: {details.get('engine_condition', 'Not provided')}
- A/C Working: {details.get('ac_working', 'Not provided')}
- All Electronics Working: {details.get('electronics_working', 'Not provided')}

ADDITIONAL NOTES:
{details.get('notes', 'None')}

{'LOCATION: ' + details.get('location', '') if details.get('location') else ''}

Please analyze all the above information{' along with the provided images' if image_count > 0 else ''} and respond with ONLY valid JSON in this exact structure:

{{
  "estimated_value": {{
    "low": <integer USD>,
    "mid": <integer USD>,
    "high": <integer USD>,
    "currency": "USD"
  }},
  "condition_score": <integer 1-10>,
  "condition_grade": "<Excellent|Good|Fair|Poor|Salvage>",
  "market_summary": "<2-3 sentence summary of the vehicle's market position>",
  "detailed_report": {{
    "exterior": "<assessment of exterior condition based on images and inputs>",
    "interior": "<assessment of interior condition>",
    "mechanical": "<assessment of mechanical condition>",
    "safety": "<safety concerns if any>",
    "rust_corrosion": "<rust and corrosion assessment>",
    "tires_wheels": "<tire and wheel assessment>"
  }},
  "pros": ["<pro 1>", "<pro 2>", "<pro 3>", "..."],
  "cons": ["<con 1>", "<con 2>", "..."],
  "recommendations": ["<recommendation 1>", "<recommendation 2>", "..."],
  "negotiation_tips": "<tips for buyer or seller negotiation>",
  "comparable_market_value": "<brief note on comparable vehicles in current market>",
  "inspection_priority": ["<item needing immediate attention 1>", "..."],
  "value_factors": {{
    "positive": ["<factor increasing value>", "..."],
    "negative": ["<factor decreasing value>", "..."]
  }}
}}"""


def extract_json(text: str) -> dict:
    """Extract JSON from response text, handling markdown code blocks."""
    text = text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        # Remove first and last lines (``` markers)
        text = "\n".join(lines[1:-1] if lines[-1] == "```" else lines[1:])
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        # Try to find JSON object in text
        start = text.find("{")
        end = text.rfind("}") + 1
        if start != -1 and end > start:
            return json.loads(text[start:end])
        raise ValueError("Could not parse JSON from response")


if __name__ == "__main__":
    app.run(debug=True, port=5001)
