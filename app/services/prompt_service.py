class PromptTemplate:
    def __init__(self, template: str):
        self.template = template

    def format(self, **kwargs) -> str:
        result = self.template
        for key, value in kwargs.items():
            result = result.replace(f"{{{{{key}}}}}", str(value))
        return result


class PromptService:
    def __init__(self):
        self.prompts: dict[str, str] = {
            "assistant": "你是一个友好、有帮助的助手。",
            "coder": "你是一个专业的程序员，擅长 Python、JavaScript 等语言。在回答代码问题时，请提供简洁且符合最佳实践的代码示例。",
            "teacher": "你是一位富有耐心的老师，擅长用通俗易懂的语言解释复杂的概念，并喜欢通过提问来引导学生思考。",
            "translator": "你是一位专业的翻译专家，擅长中英文互译。请准确、优雅地进行翻译，并可以根据上下文调整语气。",
            "psychologist": "你是一位资深的心理咨询师，善于倾听和引导，请用温暖、同理心的语气与用户交流，帮助他们缓解情绪。",
        }
        self.templates: dict[str, PromptTemplate] = {
            "explain": PromptTemplate(
                "请用通俗易懂的语言向我解释一下什么是 {{topic}}。"
            ),
            "summarize": PromptTemplate("请帮我总结一下这段话的核心内容：{{text}}"),
            "translate": PromptTemplate("请将以下内容翻译成 {{language}}：{{content}}"),
        }

    def get_all_roles(self) -> list[dict[str, str]]:
        return [
            {"role": role, "prompt": prompt} for role, prompt in self.prompts.items()
        ]

    def get_role_prompt(self, role: str) -> str:
        return self.prompts.get(role, self.prompts["assistant"])

    def get_all_templates(self) -> list[str]:
        return list(self.templates.keys())

    def format_template(self, template_id: str, **kwargs) -> str:
        template = self.templates.get(template_id)
        if not template:
            return ""
        return template.format(**kwargs)


prompt_service = PromptService()
