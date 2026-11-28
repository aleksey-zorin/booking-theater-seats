"""Общие миксины для классовых представлений проекта."""


class DataMixin:
    """Примесь для общих атрибутов и контекста представлений."""

    # Заголовок страницы по умолчанию; задаётся в классе представления.
    title_page = None

    # Дополнительный статический контекст.
    extra_context = {}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.title_page:
            # Django автоматически подмешивает extra_context в контекст.
            self.extra_context["title"] = self.title_page

    def get_mixin_context(self, context, **kwargs):
        """Дополняет контекст заголовком и переданными значениями."""
        if self.title_page:
            context["title"] = self.title_page
        context.update(kwargs)
        return context
