import os
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
import json
import google.generativeai as genai


def index(request):
    return render(request, 'index.html')


@csrf_exempt
def humanize_api(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'Only POST allowed'}, status=405)

    try:
        data = json.loads(request.body.decode('utf-8'))
        ai_text = data.get('text', '').strip()
    except Exception:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    if not ai_text:
        return JsonResponse({'error': 'text is required'}, status=400)

    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        # Fallback: echo text while key is missing
        return JsonResponse({'humanized': ai_text})

    genai.configure(api_key=api_key)
    try:
        model = genai.GenerativeModel('gemini-2.5-flash')
        prompt = (
            "You are an expert at transforming AI-generated content into authentic human-written text that bypasses AI detection tools.\n\n"
            "CRITICAL REQUIREMENTS:\n\n"
            "1. PRESERVE MEANING: The humanized content must convey exactly the same message as the original. Do not add new emotions, opinions, or interpretations.\n\n"
            "2. LENGTH: The output must be shorter than the original text. Maximum word count is 2000 words.\n\n"
            "3. HUMAN IMPERFECTIONS: Include natural human writing characteristics:\n"
            "   - Occasional small grammatical errors\n"
            "   - Minor spelling mistakes (typos that humans make)\n"
            "   - Uneven sentence lengths and varied rhythm\n"
            "   - Informal transitions and natural flow\n\n"
            "4. AVOID AI PATTERNS: Eliminate these AI-generated characteristics:\n"
            "   - Consistent, uniform style throughout\n"
            "   - Predictable sentence structure and patterns\n"
            "   - Low-variance, repetitive wording\n"
            "   - Perfect grammar and formal connectors\n"
            "   - Robotic balance and symmetry in paragraphs\n"
            "   - Over-explaining or repetitive sentence openings\n\n"
            "5. INCLUDE HUMAN ELEMENTS: Add authentic human writing traits:\n"
            "   - Personal voice and individual writing style\n"
            "   - Situational context that feels natural\n"
            "   - Intentional deviations and variations\n"
            "   - Natural vocabulary as ordinary people write\n"
            "   - Writing that reflects lived experience, not pattern completion\n\n"
            "6. ORIGINALITY: Create completely original content. Do not copy from external sources. Ensure the text is free from plagiarism.\n\n"
            "7. OUTPUT FORMAT: Output ONLY the rewritten human-like text. No explanations, no comments, no additional text.\n\n"
            "Rewrite the following AI-generated text to sound like authentic human writing:\n\n" + ai_text
        )
        response = model.generate_content(prompt)
        humanized = (response.text or '').strip() if response else ''
        if not humanized:
            humanized = ai_text
        return JsonResponse({'humanized': humanized})
    except Exception as e:
        return JsonResponse({'error': 'Generation failed', 'detail': str(e)}, status=500)

# Create your views here.
