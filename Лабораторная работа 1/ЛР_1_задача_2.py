disk_mb = 1.44
str_count = 100
strok = 50
simv = 25
bait = 4

disk_b = disk_mb * 1024 * 1024
one_page = strok * simv * bait
one_book = one_page * str_count
res = int(disk_b / one_book)

print("Количество книг, помещающихся на дискету:", res)
