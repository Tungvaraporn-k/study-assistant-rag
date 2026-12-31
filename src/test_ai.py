from google import genai

client = genai.Client()

interaction = client.interactions.create(
    model="gemini-3.5-flash-lite",
    input="อธิบายคำว่า equilibrium สั้นๆ เป็นภาษาไทย"
)
print(interaction.output_text)