from game_repository import *

def menu():
    print("\nGAME LIBRARY MANAGER")
    print("1. Add game")
    print("2. List games")
    print("3. Update status")
    print("4. Delete game")
    print("5. Best rated game")
    print("0. Exit")


while True:
    menu()
    choice = input("Choose an option: ")

    if choice == '1':
        title = input('Enter game title: ')
        genre = input('Enter game genre: ')
        platform = input('Enter game platform: ')
        year = int(input('Enter release year: '))
        rating = float(input('Enter game rating (0-10): '))
        status = input('Enter game status (Played/Playing/To Play): ')
    
        add_game(title, genre, platform, year, rating, status)
        print("Game added!")
   
    
    elif choice == '2':
        games = list_games()
        if games:
            for game in games:
                print(f"{game[0]}. {game[1]} ({game[4]}) - {game[2]} on {game[3]} - Rating: {game[5]} - Status: {game[6]}")
        else:
            print("No games found.")


    elif choice == '3':
        try:
            game_id = int(input('Enter game ID to update: '))
            status = input('Enter new status (Played/Playing/To Play): ')
            update_status(game_id, status)
            print("Status updated!")

        except ValueError:
            print("Invalid ID. Please enter a number.")   
    

    elif choice == '4':
        try:
            game_id = int(input('Enter game ID to delete: '))
            delete_game(game_id)
            print("Game deleted!")
        except ValueError:
            print("Invalid ID. Please enter a number.")      
            
    
    elif choice == '5':
        best_game = best_rated_game()
        if best_game:
            print(f"Best Rated Game: {best_game[0]} - Rating: {best_game[1]}")
        else:
            print("No games found.")
    
    elif choice == '0':
        break

    else: 
        print("Invalid option. Please try again.")