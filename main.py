from statsbombpy import sb

# Aqui você pixa todas as competições da API
competitions = sb.competitions()
# print(competitions.)

# pegar partidas: competition, season 27
matches = sb.matches(competition_id = 9, season_id=27)

