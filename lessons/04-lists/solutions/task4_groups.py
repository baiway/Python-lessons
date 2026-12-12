pupils = ["Ada", "Alan", "Grace", "Tim", "Margaret", "Linus", "Guido", "Barbara", "Dennis", "Katherine"]
group_size = 4

# `start` is the index of the first pupil in each group: 0, 4, 8, ...
group_number = 1
for start in range(0, len(pupils), group_size):
    # If `start + group_size` is past the end of the list, the slice just stops
    # at the end of the list, so the last group can be smaller than the others
    group = pupils[start:start + group_size]
    print(f"Group {group_number}: {group}")
    group_number = group_number + 1
