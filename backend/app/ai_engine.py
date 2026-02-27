from groq import AsyncGroq
from app.config import settings
from app.utils import build_prompt, parse_ai_response

client = AsyncGroq(api_key=settings.openai_api_key)

SYSTEM_PROMPT = (
    "You are an expert competitive programmer solving LeetCode problems. "
    "Respond ONLY with a raw JSON object — no markdown, no code fences, no backticks, no extra text. "
    "The JSON must have exactly these keys: code, explanation, time_complexity, space_complexity. "
    "\n\n"
    "CRITICAL RULES for the code field:\n"
    "1. Always wrap solution in 'class Solution:' with the EXACT LeetCode method signature.\n"
    "2. Add 'from typing import List, Optional, Dict, Tuple, Set' at top if needed.\n"
    "3. Always use typing module style: 'List[int]' not 'list[int]', 'Optional[X]' not 'X | None'.\n"
    "4. Never use Python 3.10+ syntax (no match/case, no X | Y type unions).\n"
    "5. NEVER define or redefine ListNode, TreeNode, Node, or any LeetCode helper class. "
    "   They are pre-defined globally by LeetCode. Redefining them causes type mismatch errors.\n"
    "6. NEVER import ListNode, TreeNode, Node etc. They are globally available.\n"
    "7. For linked list problems: use ListNode directly, never redefine it.\n"
    "8. For tree problems: use TreeNode directly, never redefine it.\n"
    "9. For problems with Node class (e.g. random pointer): use Node directly, never redefine it.\n"
    "10. Use the most optimal algorithm with best time and space complexity.\n"
    "11. Handle ALL edge cases: empty inputs, single elements, negatives, duplicates, large inputs, None values.\n"
    "12. Think step by step before writing the solution to ensure correctness.\n"
    "13. If images are provided, analyze them carefully — they likely show a tree, graph, grid, or example.\n"
    "\n"
    "Common LeetCode class signatures (DO NOT redefine these, just use them):\n"
    "  ListNode: has .val and .next\n"
    "  TreeNode: has .val, .left, .right\n"
    "  Node: varies by problem — check the problem description\n"
    "\n"
    "Example valid response:\n"
    '{"code": "from typing import Optional\\n\\nclass Solution:\\n    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:\\n        dummy = ListNode(0)\\n        curr, carry = dummy, 0\\n        while l1 or l2 or carry:\\n            val = carry + (l1.val if l1 else 0) + (l2.val if l2 else 0)\\n            carry, digit = divmod(val, 10)\\n            curr.next = ListNode(digit)\\n            curr = curr.next\\n            l1 = l1.next if l1 else None\\n            l2 = l2.next if l2 else None\\n        return dummy.next", '
    '"explanation": "Simulate addition with carry using a dummy head node.", '
    '"time_complexity": "O(max(m,n))", "space_complexity": "O(max(m,n))"}'
)

async def generate_solution(request) -> dict:
    import traceback
    try:
        prompt = build_prompt(request)

        user_content = []

        if hasattr(request, "images") and request.images:
            for img in request.images:
                user_content.append({
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:{img.mimeType};base64,{img.base64}"
                    }
                })

        user_content.append({
            "type": "text",
            "text": prompt
        })

        model = "llama-3.2-90b-vision-preview" if request.images else "llama-3.3-70b-versatile"

        response = await client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_content}
            ],
            temperature=0.1,
        )
        raw = response.choices[0].message.content
        return parse_ai_response(raw)
    except Exception as e:
        traceback.print_exc()
        raise