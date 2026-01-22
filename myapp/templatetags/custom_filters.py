from django import template

register = template.Library()


@register.filter
def split(value, separator):
    """
    Split a string by a separator and return a list
    Usage: {{ string_value|split:',' }}
    """
    if value:
        return value.split(separator)
    return []


@register.filter
def replace_underscore(value):
    """
    Replace underscores with spaces
    Usage: {{ 'hello_world'|replace_underscore }}
    """
    if value:
        return value.replace('_', ' ')
    return value
