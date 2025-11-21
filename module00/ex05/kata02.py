kata = (2019, 9, 25, 3, 30)
from datetime import datetime
date_time = datetime(*kata)
resultat = date_time.strftime("%m/%d/%Y %I:%M")
print(resultat)



