
from pathlib import Path

# Обчислюємо загальну та середню заробітну плату
def calculate_salary_stats(file_path):
    
    total_salary = 0.0
    count = 0
    
    try:
        # Відкриваємо файл для читання    
        with open(file_path, 'r', encoding="utf-8") as file:
            
            # Зчитуємо файл рядок за рядком
            for line in file:
                
                # Розділяємо рядок на ім'я та зарплату
                result = line.strip().split(",")
                name = result[0].strip()
                
                # Перевіряємо, чи ім'я не порожнє та чи є два елементи у списку
                if not name:
                    raise ValueError("Ім'я відсутнє")
                
                # Перевіряємо, чи є два елементи у списку               
                if len(result) != 2:
                    raise ValueError("Неправильний формат даних")
            
                # Накопичуємо суму зарплат та кількість працівників
                total_salary = total_salary + float(result[1])            
                count = count + 1
            
            # Обчислюємо середню зарплату, уникаючи ділення на нуль                        
            if count == 0:
                average_salary = 0.0
            
            # Обчислюємо середню зарплату, якщо є працівники    
            else:
                average_salary = total_salary / count
            
            # Повертаємо загальну та середню зарплату    
            return total_salary, average_salary

    # Обробляємо можливі помилки при відкритті файлу та обчисленні зарплати
    except FileNotFoundError:
        print(f"Файл {file_path} не знайдено.")
        return 0.0, 0.0
    
    # Обробляємо помилки при обчисленні зарплати
    except ValueError:
        print(f"Помилка обробки файлу {file_path}.")
        return 0.0, 0.0
    
    # Обробляємо інші помилки читання файлу
    except OSError:
        print(f"Не вдалося прочитати файл {file_path}.")
        return 0.0, 0.0
                  
# Основна частина програми
if __name__ == "__main__":
    file_path = Path(__file__).resolve().parent / "salary.txt"

    # Викликаємо функцію для обчислення загальної та середньої зарплати
    total, average = calculate_salary_stats(file_path)

    print(f"Загальна сума заробітної плати: {total}")
    print(f"Середня заробітна плата: {average}")
