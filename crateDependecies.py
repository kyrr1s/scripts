import re
import idautils
import idc

def find_rust_crates():
    pattern = r".cargo(/|\\)registry(/|\\)src(/|\\).*?-[a-f0-9]{16}(/|\\)(.*?\d+.\d+.\d+)"
    regex = re.compile(pattern, re.IGNORECASE)
    
    print("[*] Searching for Rust crate dependencies...")
    
    found_versions = set()
    
    for string_ea in idautils.Strings():
        string_value = str(string_ea)
        if string_value:
            matches = regex.findall(string_value)
            for version in matches:
                if version:
                    found_versions.add(version[-1])
    
    if found_versions:
        print(f"\n[+] Found {len(found_versions)} Rust crate versions:")
        for version in sorted(found_versions):
            print(f"    {version}")
    else:
        print("\n[-] No Rust crate dependencies found")
    
    return sorted(found_versions)

# Запуск скрипта
if __name__ == "__main__":
    find_rust_crates()