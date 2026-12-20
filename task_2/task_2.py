
import pathlib


def get_cats_info(path):
    cats_list = []   # збираємо інформацію про всіх котів у список словників
    
    try:
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                clean_line = line.rstrip("\r\n")
                if not clean_line:
                    continue
                
                # під кожного кота створюється окремий словник з його даними
                cat_id, name, age = clean_line.split(",")
                cat_dict = {
                    "id": cat_id,
                    "name": name,
                    "age": age
                }
                cats_list.append(cat_dict)
                
    except FileNotFoundError:
        print(f"Помилка: Файл за шляхом '{path}' не знайдено.")
        return []
    
    except (OSError, UnicodeDecodeError) as e:
        print(f"Виникла непередбачувана помилка: {e}")
        return []
                    
    except ValueError:
        print("Некоректні дані")
        return []
                    
    return cats_list


# Перевірка роботи скрипту
if __name__ == "__main__":
    # 1. Абсолютний шлях до папки, де лежить скрипт (task_2.py)
    current_dir = pathlib.Path(__file__).resolve().parent
    
    # 2. Об'єднання шляху до папки з назвою файлу cats_info.txt
    file_path = current_dir / "cats_info.txt"
    
    # 3. Передача динамічного шляху у функцію
    cats_info = get_cats_info(file_path)
    print(cats_info)