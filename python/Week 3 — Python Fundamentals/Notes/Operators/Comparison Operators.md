# Comparison Operators — Complete Notes

Comparison operators compare two values and return either **`True` or `False`**.

|Operator|Meaning|Example|Result|
|---|---|---|---|
|`==`|Equal to|`10 == 10`|`True`|
|`!=`|Not equal to|`10 != 5`|`True`|
|`>`|Greater than|`10 > 5`|`True`|
|`<`|Less than|`5 < 10`|`True`|
|`>=`|Greater than or equal|`10 >= 10`|`True`|
|`<=`|Less than or equal|`5 <= 10`|`True`|

### Example

```
cpu = 75

print(cpu == 75)
print(cpu != 80)
print(cpu > 70)
print(cpu < 90)
print(cpu >= 75)
print(cpu <= 75)
```

All six produce Boolean results.

### Important

`=` and `==` are different:

```
cpu = 75      # assignment
cpu == 75     # comparison
```

And:

```
cpu > 80
```

asks whether CPU is greater than 80.

```
cpu >= 80
```

asks whether CPU is greater than **or equal to** 80.

**Comparison Operators are now complete.** ✅