#ELEMENT AWAL
setA = {1,2,3,4,5}
setB = {4,5,6,7,8}
print(setA)
print(setB)

#MENAMBAHKAN ELEMENT
setA.add(10)

#MENGHAPUS ELEMENT
setB.discard(8)

#UNION = menggabungkan
print(setA|setB)

#INTERSECTION = menggabungkan value sama
print(setA&setB)

#DIFFERENCES = data yang tidak ada di value selain value itu sendiri
print(setA-setB)

#SYMETRIC DIFFERENCE = menampilkan data tapi tidak menampilkan yang sama (duplikasi)
print(setA^setB)