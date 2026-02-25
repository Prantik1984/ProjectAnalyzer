from tree_sitter_languages import get_parser

LANG_BY_EXT = {
    ".py": "python",
    ".js": "javascript",
    ".ts": "typescript",
    ".tsx": "tsx",
    ".cs": "c_sharp",
    ".go": "go",
}

NODE_TYPES = {
    "python": {"function_definition", "class_definition"},
    "javascript": {"function_declaration", "method_definition", "class_declaration"},
    "typescript": {"function_declaration", "method_definition", "class_declaration"},
    "tsx": {"function_declaration", "method_definition", "class_declaration"},
    "c_sharp": {"method_declaration", "class_declaration", "constructor_declaration"},
    "go": {"function_declaration", "method_declaration", "type_declaration"},
}
class ChunkOperator:
    def chunk_code(self,code: str, ext: str, min_chars=200):
        lang = LANG_BY_EXT.get(ext)
        if not lang:
            return []

        parser = get_parser(lang)

