food=["palav","idli","dosa"]
k=[i.upper() for i in food]
print(k)

item={
    "rate":78,
    "yh":89,
    "ratee":7,
    "yhh":8,
    "juu":80
}
total=0
for keys,values in item.items():
    total+=values
print(total)

k=[x for x in range(1,11)]
i=[p**2 for p in k]
print(i)

l=[
    {
        "hi":"ji",
        "ki":"io"
    },
    {
        "hi":"jii",
        "ki":"ioo"
    }
]
for i in l:
    print(i["hi"],"-",i["ki"])

stu={
    "shmga":78,
    "mysuru":8,
    "jyan":90,
    "jyian":9
}
i={j:k for j,k in stu.items() if k>10}
print(i)


