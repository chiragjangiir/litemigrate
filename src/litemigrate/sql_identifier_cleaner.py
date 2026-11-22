class SqlIdentifierCleaner:
    @staticmethod
    def clean(ident: str) -> str:
        if not ident:
            return ""
        s = ident.strip()
        if (s.startswith('"') and s.endswith('"')) or \
           (s.startswith('`') and s.endswith('`')) or \
           (s.startswith('[') and s.endswith(']')):
            return s[1:-1]
        return s
