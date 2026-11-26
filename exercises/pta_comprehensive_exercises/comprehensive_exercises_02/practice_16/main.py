votes = input().strip()

voted = set()

if votes:
    for x in votes.split(','):
        voted.add(int(x.strip()))

second_squad = {6, 7, 8, 9, 10}
no_vote = sorted(second_squad - voted)
print(' '.join(map(str, no_vote)))
