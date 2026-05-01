from flask import Flask, request, jsonify
from flask_cors import CORS
from collections import defaultdict, deque
import heapq

app = Flask(__name__)
CORS(app)


metro_lines = {

"Green": [
"Madavara","Chikkabidarakallu","Manjunathanagar","Nagasandra",
"Dasarahalli","Jalahalli","Peenya Industry","Peenya",
"Goraguntepalya","Yeshwantpur","Sandal Soap Factory",
"Mahalakshmi","Rajajinagar","Kuvempu Road","Srirampura",
"Sampige Road","Majestic","Chickpete","KR Market",
"National College","Lalbagh","South End Circle","Jayanagar",
"Ragigudda","JP Nagar","Banashankari","RV Road",
"Yelachenahalli","Konanakunte Cross","Doddakallasandra",
"Vajarahalli","Thalaghattapura","Silk Institute"
],

"Purple": [
"Challaghatta","Kengeri","Kengeri Bus Terminal","Pattanagere",
"Jnanabharathi","Nayandahalli","Rajarajeshwari Nagar",
"Mysuru Road","Deepanjali Nagar","Attiguppe","Vijayanagar",
"Hosahalli","Magadi Road","Majestic","Central College",
"Vidhana Soudha","Cubbon Park","MG Road","Trinity",
"Halasuru","Indiranagar","Swami Vivekananda Road",
"Baiyappanahalli","KR Pura","Garudacharpalya","Hoodi",
"Seetharam Palya","Nallurhalli","Sri Sathya Sai Hospital",
"Kadugodi Tree Park","Pattandur Agrahara",
"Whitefield (Kadugodi)"
],

"Yellow": [
"RV Road","Jayadeva Hospital","BTM Layout","Silk Board",
"Bommanahalli","Hongasandra","Kudlu Gate","Singasandra",
"Hosa Road","Beratena Agrahara","Electronic City",
"Konnapana Agrahara","Huskur Road","Hebbagodi","Bommasandra"
],

"Blue": [
"Kempegowda International Airport","Airport City","Doddajala",
"Yelahanka","Bagalur Cross","Bettahalasuru","Jakkur Cross",
"Kodigehalli","Hebbal","Kempapura","Veerannapalya",
"Nagawara","Kalyan Nagar","HRBR Layout","HBR Layout",
"Horamavu","Kasturinagar","Benniganahalli","KR Pura",
"Mahadevapura","DRDO Sports Complex","Doddanekundi",
"ISRO (Karthik Nagar)","Marathahalli","Devarabeesanahalli",
"Kadubeesanahalli","Bellandur","Iblur","Agara Lake",
"HSR Layout","Silk Board"
],

"Pink": [
"Kalena Agrahara","Hulimavu","IIM Bangalore","JP Nagar 4th Phase",
"Jayadeva Hospital","Dairy Circle","Lakkasandra",
"Langford Town","Rashtriya Military School","MG Road",
"Shivajinagar","Cantonment","Pottery Town",
"Tannery Road","Venkateshpura","Kadugundanahalli",
"Nagawara"
]
}

# ---------------- GRAPH ----------------
graph = defaultdict(list)
station_lines = defaultdict(set)

for line, stations in metro_lines.items():
    for i in range(len(stations)):
        station_lines[stations[i]].add(line)
        if i < len(stations)-1:
            a, b = stations[i], stations[i+1]
            graph[a].append(b)
            graph[b].append(a)


def shortest_path(src, dest, blocked=set()):
    queue = deque([[src]])
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == dest:
            return path

        if node not in visited:
            visited.add(node)
            for n in graph[node]:
                if (node, n) not in blocked and n not in path:
                    queue.append(path + [n])
    return []


def k_paths(src, dest, k=6):
    routes = []
    seen = set()
    heap = []

    first = shortest_path(src, dest)
    if not first:
        return []

    routes.append(first)
    seen.add(tuple(first))

    for _ in range(k-1):
        last = routes[-1]

        for i in range(len(last)-1):
            blocked = {(last[i], last[i+1])}
            new_path = shortest_path(src, dest, blocked)

            if new_path:
                key = tuple(new_path)
                if key not in seen:
                    heapq.heappush(heap, (len(new_path), new_path))
                    seen.add(key)

        if heap:
            routes.append(heapq.heappop(heap)[1])
        else:
            break

    return routes

# ---------------- SEGMENTS ----------------
def get_line(a, b):
    return list(station_lines[a].intersection(station_lines[b]))[0]

def get_segments(path):
    segments = []
    changes = []
    current_line = None

    for i in range(len(path)-1):
        a, b = path[i], path[i+1]
        line = get_line(a, b)

        if current_line is None:
            current_line = line
        elif line != current_line:
            changes.append({
                "station": a,
                "change": f"{current_line} → {line}"
            })
            current_line = line

        segments.append({"from": a, "to": b, "line": line})

    return segments, changes

# ---------------- FARE ----------------
def calculate_fare(n):
    if n <= 2: return 10
    elif n <= 4: return 20
    elif n <= 6: return 30
    elif n <= 8: return 40
    elif n <= 10: return 50
    elif n <= 13: return 60
    elif n <= 18: return 70
    elif n <= 26: return 80
    else: return 90


@app.route('/stations')
def stations():
    return jsonify(sorted(graph.keys()))

@app.route('/route', methods=['POST'])
def route():
    data = request.json
    src = data['source']
    dest = data['destination']

    paths = k_paths(src, dest, 6)

    results = []
    for path in paths:
        segments, changes = get_segments(path)

        results.append({
            "path": path,
            "segments": segments,
            "changes": changes,
            "stations": len(path)-1,
            "fare": calculate_fare(len(path)-1)
        })

    results.sort(key=lambda x: x["stations"])
    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)