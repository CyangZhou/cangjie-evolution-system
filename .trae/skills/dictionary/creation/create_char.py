import os

def main():
    guide_path = os.path.join(os.path.dirname(__file__), 'CREATION_GUIDE.md')
    template_path = os.path.join(os.path.dirname(__file__), 'templates', 'char_skill_template.md')
    
    print("=== 单字技能造字指南 ===")
    if os.path.exists(guide_path):
        with open(guide_path, 'r', encoding='utf-8') as f:
            print(f.read())
    else:
        print("Creation Guide not found.")
        
    print("\n=== 单字技能模板 ===")
    if os.path.exists(template_path):
        with open(template_path, 'r', encoding='utf-8') as f:
            print(f.read())
    else:
        print("Template not found.")

if __name__ == "__main__":
    main()
