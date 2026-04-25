import copy
import json
import os
from src.tools.array_tools import dict_to_json_str

# @class JsonManager
# @description Comprehensive class for managing, comparing, and transforming JSON data.
#              Supports deep path navigation (e.g., "data/user/id") for all operations.
class JsonManager:
    def __init__(self, data=None):
        if data is None:
            self._data = {}
        elif isinstance(data, JsonManager):
            self._data = copy.deepcopy(data.to_json())
        else:
            self._data = copy.deepcopy(data)

    # @method _get_keys
    # @description Private helper to normalize and split paths into a list of keys.
    def _get_keys(self, path):
        if path is None: return []
        return str(path).replace('.', '/').strip('/').split('/')
    # @method keys
    # @description Returns a flat list of all deep paths in the JSON structure (e.g. "merchant/name").
    #              Only leaf paths (paths with a non-dict value) are included.
    # @return list A list of path strings navigable via get()/set().
    def keys(self) -> list:
        result = []
        self._collect_keys(self._data, "", result)
        return result

    def _collect_keys(self, obj, prefix, result):
        if isinstance(obj, dict):
            for k, v in obj.items():
                path = f"{prefix}/{k}" if prefix else k
                if isinstance(v, dict):
                    self._collect_keys(v, path, result)
                else:
                    result.append(path)
        elif isinstance(obj, list):
            for i, v in enumerate(obj):
                path = f"{prefix}/{i}" if prefix else str(i)
                self._collect_keys(v, path, result)
    # @method clean
    # @description Resets the internal data to an empty dictionary.
    def clean(self) -> None:
        self._data = {}

    # @method clone
    # @description Returns a new JsonManager object with a deep copy of the current data.
    # @return JsonManager A new independent instance.
    def clone(self):
        return JsonManager(copy.deepcopy(self._data))

    # @method copy
    # @description Updates existing keys with values from the target. Does not add new keys.
    # @param target JsonManager The source of new values.
    def copy(self, target) -> None:
        if not isinstance(target, JsonManager):
            return
        target_data = target.to_json()
        if isinstance(self._data, dict) and isinstance(target_data, dict):
            for key in self._data:
                if key in target_data:
                    self._data[key] = copy.deepcopy(target_data[key])

    # @method merge
    # @description Merges target data into actual. Adds new keys and handles None values.
    # @param target JsonManager The source to merge.
    def merge(self, target) -> None:
        if not isinstance(target, JsonManager):
            return
        target_data = target.to_json()
        if isinstance(self._data, dict) and isinstance(target_data, dict):
            for key, t_val in target_data.items():
                if key in self._data:
                    s_val = self._data[key]
                    if s_val is None and t_val is not None:
                        self._data[key] = copy.deepcopy(t_val)
                    elif t_val is None and s_val is not None:
                        pass # Preserve actual value
                    else:
                        self._data[key] = copy.deepcopy(t_val)
                else:
                    self._data[key] = copy.deepcopy(t_val)

    # @method set
    # @description Sets a value in a deep path (e.g., "v1/api/token"). 
    #              Creates intermediate dictionaries if they don't exist.
    def set(self, path, value) -> None:
        if not isinstance(self._data, dict) or path is None:
            return

        keys = self._get_keys(path)
        current = self._data
        val_to_set = copy.deepcopy(value.to_json()) if isinstance(value, JsonManager) else copy.deepcopy(value)

        for i in range(len(keys) - 1):
            key = keys[i]
            if key not in current or not isinstance(current[key], dict):
                current[key] = {}
            current = current[key]

        current[keys[-1]] = val_to_set

    # @method get
    # @description Retrieves a value from a deep path. Supports list indexing.
    def get(self, path, default=None):
        if not isinstance(self._data, (dict, list)) or path is None:
            return default
        
        keys = self._get_keys(path)
        current = self._data
        try:
            for key in keys:
                if isinstance(current, list):
                    current = current[int(key)]
                else:
                    current = current[key]
            return current
        except (KeyError, TypeError, IndexError, ValueError):
            return default

    # @method remove
    # @description Deletes a key or a deep path from the data.
    def remove(self, path) -> None:
        if not isinstance(self._data, (dict, list)) or path is None:
            return

        keys = self._get_keys(path)
        current = self._data
        try:
            for i in range(len(keys) - 1):
                key = keys[i]
                current = current[int(key)] if isinstance(current, list) else current[key]
            
            last_key = keys[-1]
            if isinstance(current, dict):
                current.pop(last_key, None)
            elif isinstance(current, list):
                current.pop(int(last_key))
        except (KeyError, TypeError, IndexError, ValueError):
            pass

    # @method contains
    # @description Checks if a deep path exists in the structure.
    def contains(self, path) -> bool:
        # We use a unique sentinel to differentiate 'None' value from 'Not Found'
        sentinel = object()
        return self.get(path, sentinel) is not sentinel

    # @method to_json
    # @description Returns the raw internal data.
    def to_json(self):
        return self._data

    # @method to_str
    # @description Converts the to_json() result into a formatted JSON string.
    # @return string JSON representation.
    def to_str(self) -> str :
        return dict_to_json_str(self.to_json())

    # @method get_differences
    # @description Core engine for finding mismatches between two data structures.
    def get_differences(self, other, compare_values=True, strict_mode=True) -> list:
        if not isinstance(other, JsonManager): 
            return ["root: type_mismatch (Not a JsonManager)"]
        diffs = []
        self._find_diffs(self._data, other.to_json(), "root", diffs, compare_values, strict_mode)
        return diffs
    # @method equals
    # @description It compare the current JSonManager with another JSonManagerm this comparation is in the 
    #               structure and the value of the fields, if a value is different or a key exists or 
    #               not then the fuknction return false.
    # #param other JSonManager It is the another JSonManager to verify the dtructure and the values are the same.
    # @return bool It is true both objects has the same keys with the same values.
    def equals(self, other) -> bool:
        return len(self.get_differences(other, True, True)) == 0

    # @method compare
    # @description It compare the structure of the current JSonManager and the structure of another 
    #               JSonManager, if a key exists or nor in one of this structure then return 
    #               false, the values of the keys are not compared.
    # #param other JSonManager It is the another JSonManager to compare the structure
    # @return bool It is true if the structure of both structure are the same..
    def compare(self, other) -> bool:
        return len(self.get_differences(other, False, True)) == 0

    # @method includes
    # @description It verify the keys of the current JsonManager exists in the another JSonManager object.
    #               if one of the current keys not exists in the another JsonManager then return false.
    #               if the another JSonManager has more keys than the current keys, these keys are nto evaluated.
    # #param other JSonManager It is the another JSonManager to verify the current keys exists.
    # @return bool It is true if the all keys of the current object exists in another object.
    def includes(self, other) -> bool:
        return len(self.get_differences(other, True, False)) == 0

    def _find_diffs(self, obj1, obj2, path, diffs, compare_values, strict_mode):
        if type(obj1) != type(obj2):
            diffs.append(f"{path}: type_mismatch ({type(obj1).__name__} vs {type(obj2).__name__})")
            return
        if isinstance(obj1, dict):
            keys = obj1.keys() if not strict_mode else set(obj1.keys()) | set(obj2.keys())
            for k in keys:
                p = f"{path}.{k}"
                if k not in obj2: diffs.append(f"{p}: missing_in_other")
                elif k not in obj1: diffs.append(f"{p}: missing_in_actual")
                else: self._find_diffs(obj1[k], obj2[k], p, diffs, compare_values, strict_mode)
        elif isinstance(obj1, list):
            if strict_mode and len(obj1) != len(obj2): 
                diffs.append(f"{path}: length_mismatch ({len(obj1)} vs {len(obj2)})")
            for i in range(min(len(obj1), len(obj2))): 
                self._find_diffs(obj1[i], obj2[i], f"{path}[{i}]", diffs, compare_values, strict_mode)
        else:
            if compare_values and obj1 != obj2: 
                diffs.append(f"{path}: value_mismatch ({obj1} vs {obj2})")

    # @method save
    # @description Serializes the current internal data and saves it to a JSON file.
    # @param json_path_file str The full path where the file will be saved.
    # @return bool True if the file was saved successfully, False otherwise.
    def save(self, json_path_file: str) -> bool:
        try:
            # Ensure the directory exists before saving
            directory = os.path.dirname(json_path_file)
            if directory and not os.path.exists(directory):
                os.makedirs(directory)
                
            with open(json_path_file, 'w', encoding='utf-8') as f:
                json.dump(self._data, f, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            # You could integrate this with ActivityLog if needed
            print(f"--- Error saving JSON file: {str(e)} ---")
            return False

    # @method load
    # @description Reads a JSON file and loads its structure into the current instance.
    # @param json_path_file str The path to the JSON file to be loaded.
    # @return bool True if the file was loaded successfully, False otherwise.
    def load(self, json_path_file: str) -> bool:
        try:
            if not os.path.exists(json_path_file):
                print(f"--- Error: File not found at {json_path_file} ---")
                return False
                
            with open(json_path_file, 'r', encoding='utf-8') as f:
                self._data = json.load(f)
            return True
        except Exception as e:
            print(f"--- Error loading JSON file: {str(e)} ---")
            return False
        
# Example:
#def test_json_persistence():
#    jm = JsonManager({"id": 123, "status": "active"})
#    
#    jm.save("log/backups/last_response.json")
#    
#    jm2 = JsonManager()
#    jm2.load("log/backups/last_response.json")
#    
#    assert jm2.get("id") == 123