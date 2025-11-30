import magiccube
import scramble
import time

from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # autorise toutes les origines


cube = magiccube.cube.Cube(3)
swap = " R U R' U' R' F R2 U' R' U' R U R' F' "
swap_c = " R U' R' U' R U R' F' R U R' U' R' F R "
to_g = " L Dw L'" + swap + " L Dw' L' "
letter_alg={
    "A":"Lw2 D' L2"+swap+"L2 D Lw2",
    "C":"Lw2 D L2"+swap+"L2 D' Lw2",
    "D":swap,
    "E":"L2"+to_g+"L2",
    "F":"Dw' L"+swap+"L' Dw",
    "G":to_g,
    "H":"Dw L'"+swap+"L Dw'",
    "I":"Lw D' L2"+swap+"L2 D Lw'",
    "J":"Dw2 L"+swap+"L' Dw2",
    "K":"D'"+to_g+"D",
    "L":"L'"+swap+"L",
    "N":"Dw L"+swap+"L' Dw'",
    "O":"D2"+to_g+"D2",
    "P":"Dw' L'"+swap+"L Dw",
    "Q":"Lw' D L2"+swap+"L2 D' Lw",
    "R":"L"+swap+"L'",
    "S":"D"+to_g+"D'",
    "T":"Dw2 L'"+swap+"L Dw2",
    "U":"D' L2"+swap+"L2 D",
    "V":"D2 L2"+swap+"L2 D2",
    "W":"D L2"+swap+"L2 D'",
    "X":"L2"+swap+"L2"
}

letter_alg_c={
    "B":"R2"+swap_c+"R2",
    "C":"R2 D'" +swap_c+"D R2",
    "D":"F2"+swap_c+"F2",
    "F":"F' D"+swap_c+"D' F",
    "G":"F'"+swap_c+"F",
    "H":"D' R"+swap_c+"R' D",
    "I":"F R'"+swap_c+"R F'",
    "J":"R'"+swap_c+"R",
    "K":"R' D'"+swap_c+"D R",
    "L":"D2 R"+swap_c+"R' D2",
    "M":"F"+swap_c+"F'",
    "N":"R' F"+swap_c+"F' R",
    "O":"R2 F"+swap_c+"F' R2",
    "P":"R F"+swap_c+"F' R'",
    "Q":"R D'"+swap_c+"D R'",
    "S":"D F'"+swap_c+"F D'",
    "T":"R"+swap_c+"R'",
    "U":"D"+swap_c+"D'",
    "V":swap_c,
    "W":"D'" + swap_c + "D",
    "X":"D2"+swap_c+"D2"
}

def solve_with_op_edge(letter):
    print(" "+ letter_alg[letter])
    cube.rotate(letter_alg[letter])
def solve_with_op_corner(letter):
    print(" " + letter_alg_c[letter])
    cube.rotate(letter_alg_c[letter])

def gen_scremble():
    move_list = cube.generate_random_moves()
    move=""
    for i in move_list:
        move+= f"{i} "
    return move

def verif(edge:str,corner:str):
    edge = edge.replace(" ","")
    corner = corner.replace(" ","")
    edge_list = []
    corner_list = []

    for i in range(len(edge)):
        edge_list.append(edge[i])
    for i in range(len(corner)):
        corner_list.append(corner[i])
    print(edge_list)
    print(corner_list)
    for i in edge_list:
        solve_with_op_edge(i)
    if round(len(edge_list)/2,0) != len(edge_list):
        print("R U R' F' R U2 R' U2 R' F R U R U2 R' U'")
        cube.rotate("R U R' F' R U2 R' U2 R' F R U R U2 R' U'")
    for i in corner_list:
        solve_with_op_corner(i)
    return cube.is_done()

@app.route("/gen", methods=["GET"])
def gen_route():
    scramble = gen_scremble()
    print(scramble)
    cube.reset()
    cube.rotate(scramble)
    return jsonify({"scramble": scramble})

@app.route("/debug", methods=["GET"])
def debug_route():
    scramble = "F2 B R2 U' L2 U2 B' L' F2 U' B2 U L2 U R2 F2 L2 U' L2 F"
    print(scramble)
    cube.reset()
    cube.rotate(scramble)
    return jsonify({"scramble": scramble})

@app.route("/verif", methods=["POST"])
def verif_route():
    data = request.json
    edge = data.get("edge", "")
    corner = data.get("corner", "")
    result = verif(edge, corner)

    return jsonify({"solved": result})

if __name__ == "__main__":
    app.run(debug=True)
