import json


def dict_to_json_str(data_dict, indent=None):
    """
    Converts a dictionary into a JSON formatted string.
    
    :param data_dict: The dictionary to convert.
    :param indent: Optional; if provided, it pretty-prints the JSON 
                   with the specified number of spaces.
    :return: A string in JSON format.
    """
    try:
        return json.dumps(data_dict, indent=indent)
    except (TypeError, ValueError) as e:
        return f"Error: Object is not JSON serializable. {e}"


def array_get_dictionary_keys(dictionary):
    """
    Receives a dictionary and returns a list (array) of its keys.
    """
    if not isinstance(dictionary, dict):
        return []
    return list(dictionary.keys())

def array_to_str(arr):
    """
    Receives a list (array) and returns its JSON string representation.
    """
    # json.dumps converts Python objects into valid JSON strings
    return json.dumps(arr)
