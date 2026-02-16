todo_list = []

while True:
  if not todo_list:
    print("You ToDo list is empty")
  else:
    print("......................")
    print("......................")
    print("......................")
    print("Aqui esta todas suas tarefas:")
    print("___________________")
    index = 1
    for task in todo_list:
      print(f"{index}, {task}")
      index += 1
      print("......................")
  
  
  print("Options:")
  print("1) Add Task")
  print("2) Remove")
  print("3) Quit")

  choice = input("Enter your choice (1, 2 or 3): ")

  if choice == "1":
    new_task = input("Insira a nova task que deseja: ")
    todo_list.append(new_task)
    print(f"Task {new_task} added")
  elif choice == "2":
    if len(todo_list) == 0:
      print("A lista esta vazia")
    else:
      while True:
        try:
          task_removed = int(input("Digite o numero da task que deseja remover: "))
          if 1 <= task_removed <= len(todo_list):
            removed_task = todo_list.pop(task_removed - 1)
            print(f"Removing task {removed_task}")
            break
          else:
            print("Número fora do intervalo da lista.")
        except ValueError:
          print("Inválido. Digite apenas números.")
        
  elif  choice == "3":
    print("Quitting")
    break