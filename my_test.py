import csv
import time
import random
import os
from duckduckgo_search import DDGS

FILE_PATH = "/root/Desktop/psychology_library_v2.csv"

master_theories = {
	"Carl Jung": "Archetypes and Synchronicity",
	"Sigmund Freud": "Psychoanalysis and Dream Interpretation",
	"Alfred Adler": "Individual Psychology and Inferiority Complex",
	"Abraham Maslow": "Hierarchy of Needs and Self-actualization",
	"Viktor Frankl": "Logotherapy and Meaning of Life"
}


def ddg_search(search_term):
	print(f" {search_term}...")
	results_list = []
	try:
		with DDGS() as ddgs:
			results = ddgs.text(search_term, max_results=5)
			if results:
				for r in results:
					results_list.append({
						'title': r.get('title', 'N/A'),
						'link': r.get('href' , 'N/A'),
						'snippet': r.get('body', 'N/A')
					})
		return results_list
	except exception as e:
		print(f" x: {e}")
		return []


def save_to_csv(master, results):
	file_exists = os.path.isfile(FILE_PATH)
	with open(FILE_PATH, mode='a', newline='', encoding='utf-8') as file:
		writer = csv.writer(file)
		if not file_exists:
			writer.writerow(['Master', 'Title', 'URL', 'Snippet'])

		for item in  results:
			writer.writerow([master,item['title'], item['link'],item['snippet']])

def master_sync():
	print(f"\n--- {FILE_PATH}---")

	for master, theory in master_theories.items():
		query = f"{master} {theory} academic theory research"
		results = ddg_search(query)

		if results:
			save_to_csv(master, results)
			print(f" v: save {len(results)} {master}.")
		else:
			print(f" ! warning: no data found for {master}. plese check your network or library version.")


		wait_time = random.uniform(2,4)
		time.sleep(wait_time)

	print("\n--- Synchronization complete!you can now open files on your desktop using Gnumeric. ---")


if __name__ == "__main__":
	master_sync()







