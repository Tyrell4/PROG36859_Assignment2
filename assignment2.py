'''
Assignment No. 2
Course: PROG36859
Tyrell St. Kitts
991539017
November 29, 2026
William Barry
'''

import json
import csv
from dataclasses import dataclass, asdict

def LoadSettings():
    #Load the settings file and return it as a dictionary, or None if there's an error.
    try:
        with open("./settings.json", "r") as file:
            settings = json.load(file)
    except FileNotFoundError:
        print(f"Error: settings.json was not found.")
        return None
    except json.JSONDecodeError as e:
        print(f"Error: settings.json is not valid JSON file. {e}")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None
    
    if not isinstance(settings, dict):
        print(f"Error: settings.json doesn't have proper dictionary/json format.")
        return None

    return settings

@dataclass
class Movie:
    id: int
    title: str
    genre: str
    qty: int
    price: float
    release_date: str
    
    def __post_init__(self):
        if self.qty < 0:
            raise ValueError("Quantity can't be negative")
        if self.price < 0:
            raise ValueError("Price can't be negative")

@dataclass
class VideoGame:
    id: int
    name: str
    qty: int
    price: float
    release_date: str
    
    def __post_init__(self):
        if self.qty < 0:
            raise ValueError("Quantity can't be negative")
        if self.price < 0:
            raise ValueError("Price can't be negative")


def LoadMovieCSV(filepath):
    movies = []
    
    try:
        with open(filepath) as file:
            dict_reader = csv.DictReader(file)
            for record in dict_reader:
                movies.append(Movie(int(record["id"]), record["title"], record["genre"], int(record["qty"]), 
                                    float(record["price"]), record["release_date"]))
    except FileNotFoundError:
        print(f"Error: {filepath} was not found.")
        return None
    except (ValueError, TypeError, KeyError) as e:
        print(f"Error: bad data in {filepath}. {e}")
        return None
    except csv.Error as e:
        print(f"Error with csv: {e}")
        return None
    except Exception as e:
        print(e)
        return None
    else:
        return movies  
 
    
def LoadVideoGameCSV(filepath):
    videogames = []
    
    try:
        with open(filepath) as file:
            dict_reader = csv.DictReader(file)
            for record in dict_reader:
                videogames.append(VideoGame(int(record["id"]), record["name"], int(record["qty"]), 
                                            float(record["price"]), record["release_date"]))
    except FileNotFoundError:
        print(f"Error: {filepath} was not found.")
        return None
    except (ValueError, TypeError, KeyError) as e:
        print(f"Error: bad data in {filepath}. {e}")
        return None
    except csv.Error as e:
        print(f"Error with csv: {e}")
        return None
    except Exception as e:
        print(e)
        return None
    else:
        return videogames
    
# def WriteMovieJSON(movies, filepath):
#     #Try catch
#     with open(filepath, "w") as file :
#         for movie in movies:
#             json_data = asdict(movie)
#             json.dump(json_data, file, indent=4)

# def WriteVideoGameJSON(videogames, filepath):
#     #Try catch
#     with open(filepath, "w") as file :
#         for game in videogames:
#             json_data = asdict(game)
#             json.dump(json_data, file, indent=4)
            
    
def WriteJSON(csv_collection, filepath):
    try:
        json_data = [asdict(item) for item in csv_collection]
        with open(filepath, "w") as file :
            json.dump(json_data, file, indent=4)
    except FileNotFoundError:
        print(f"Error: {filepath} was not found.")
        return False
    except Exception as e:
        print(e)
        return False
    else:
        return True

def LoadJSON(filepath, item_class):
    json_list = []
    try:
        with open(filepath, "r") as file:
            json_dict = json.load(file)
        
        for i in range(len(json_dict)):
            json_list.append(item_class(**json_dict[i]))
    except FileNotFoundError:
        print(f"Error: {filepath} was not found.")
        print("If you haven't already, please ensure you convert data before trying to verify")
        return None
    except OSError as e:
        print(f"Error: couldn't read. {e}")
        return None
    except json.JSONDecodeError:
        print("Error: Not valid JSON")
        return None
    except (ValueError, TypeError) as e:
        print(f"Error: bad data in {filepath}. {e}")
        return None
    except Exception as e:
        print(e)
        return None
    else:
        return json_list
            

#Program will load each JSON file and compare the items from the csv to the ones from the JSON file. If an item doesn't exist in the JSON file, report it to the user
def VerifyData(csv_collection, filepath, item_class):
    print(f"Verifying {filepath} data...")
    
    json_list = LoadJSON(filepath, item_class)
    
    if json_list is None:
        print(f"Can't verify data in {filepath} until errors are corrected\n")
        return
    
    missing = False
    for item in csv_collection:
        if item not in json_list:
            print(f"Item missing from json: {item}")
            missing = True
    
    if missing is False:
        print("Data is the same")
        
    

def main():
    settings = LoadSettings()
    
    if settings is None:
        return
    
    movies = LoadMovieCSV(settings["movie_csv"])
    videogames = LoadVideoGameCSV(settings["videogame_csv"])
    
    if movies is None or videogames is None:
        return
    
    print("Data loaded")
    
    running = True
    while running:
        print("\n---Options---")
        print("Convert - 1")
        print("Verify - 2")
        print("Quit - 3")
        option = input("Your choice: ")
        print()
        
        match option:
            case '1':
                if WriteJSON(movies, settings["movie_json"]):
                    print("Movies converted to JSON")
                else:
                    print("Please take care of errors before converting")
                if WriteJSON(videogames, settings["videogame_json"]):
                    print("Games converted to JSON")
                else:
                    print("Please take care of errors before converting")
            case '2':
                VerifyData(movies, settings["movie_json"], Movie)
                VerifyData(videogames, settings["videogame_json"], VideoGame)
            case '3':
                print("Goodbye!")
                running = False
            case _:
                print("Please select one of the three options!")
        
    
    

if __name__ == "__main__":
    main()


'''
Verification
5. Program will load each JSON file and compare the items from the csv to the ones from the JSON file. If an item doesn't
    exist in the JSON file, report it to the user. Test by loading all and then deleting an item from the JSON and them compare again.
    Then it will say what was missing
    
'''

