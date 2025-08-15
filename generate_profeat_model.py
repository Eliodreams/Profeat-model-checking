def generate_prof_model(file_path):
    with open(file_path, 'r') as f:
        lines = [line.strip() for line in f if line.strip()]
    
    N, M = map(int, lines[0].split())
    start_x, start_y = map(int, lines[1].split())
    target_x, target_y = map(int, lines[2].split())
    
    wall_lines = lines[4:] if lines[3] == 'WALLS' else []
    walls = [tuple(map(int, line.split())) for line in wall_lines]
#    print(walls)

    # Check if start and target point is in the walls
    if (start_x, start_y) in walls:
        raise ValueError(f"Start position ({start_x}, {start_y}) cannot be on a wall.")
    if (target_x, target_y) in walls:
        raise ValueError(f"Target position ({target_x}, {target_y}) cannot be on a wall.")

    # Build wall formulas
    def wall_formula(direction):
        conditions = []
        for x, y in walls:
            if direction == 'r' and x > 0:
                conditions.append(f"(x+1={x} & y={y})")
            elif direction == 'l' and x < N - 1:
                conditions.append(f"(x-1={x} & y={y})")
            elif direction == 'u' and y > 0:
                conditions.append(f"(x={x} & y+1={y})")
            elif direction == 'd' and y < M - 1:
                conditions.append(f"(x={x} & y-1={y})")
        return " | ".join(conditions) if conditions else "false"

    wall_formulas = {
        'r': wall_formula('r'),
        'l': wall_formula('l'),
        'u': wall_formula('u'),
        'd': wall_formula('d'),
    }

    # Generate output
    output = []

    output.append("root feature")
    output.append("  modules maze;")
    output.append("  rewards \"step_cost\"")
    for d in ['right', 'left', 'up', 'down']:
        output.append(f"    [go_{d}] true : 1;")
    output.append("  endrewards")
    output.append("endfeature")

    output.append(f"const int N={N};")
    output.append(f"const int M={M};")
    output.append(f"const int start_x={start_x};")
    output.append(f"const int start_y={start_y};")
    output.append(f"const int target_x={target_x};")
    output.append(f"const int target_y={target_y};")

    output.append(f"formula wall2r = {wall_formulas['r']};")
    output.append(f"formula wall2l = {wall_formulas['l']};")
    output.append(f"formula wall2u = {wall_formulas['u']};")
    output.append(f"formula wall2d = {wall_formulas['d']};")

    output.append("module maze")
    output.append("  x : [0..N-1] init start_x;")
    output.append("  y : [0..M-1] init start_y;")

    output.append("  [go_right] x < N-1 & !wall2r -> 0.8:(x'=x+1) + 0.2:(x'=x);")
    output.append("  [go_left]  x > 0   & !wall2l -> 0.8:(x'=x-1) + 0.2:(x'=x);")
    output.append("  [go_up]    y < M-1 & !wall2u -> 0.8:(y'=y+1) + 0.2:(y'=y);")
    output.append("  [go_down]  y > 0   & !wall2d -> 0.8:(y'=y-1) + 0.2:(y'=y);")
    output.append("endmodule")

    output.append("label \"target\" = (x=target_x & y=target_y);")

    return "\n".join(output)



model_code = generate_prof_model("maze.txt")
with open("generated_robot_model.profeat", "w") as f:
    f.write(model_code)

print("Model generated and saved to generated_robot_model.profeat")
