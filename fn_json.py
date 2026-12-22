import json

def convert_dict_to_json_str(data: dict) -> str:
    """Перетворює словник у JSON-строку.простий текстовий формат для запису та передачі даних""
    return json.dumps(data, indent=2, ensure_ascii=False)
