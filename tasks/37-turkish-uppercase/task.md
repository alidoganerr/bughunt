# Road sign text

Write `sign_text(name, km=None)` in `solution.py`. It returns a Turkish place name in capital letters, the way it is printed on a road sign, with leading and trailing whitespace removed. If `km` is given, the distance follows after one space. Turkish has two i's: the dotted `i` becomes `İ` and the dotless `ı` becomes `I`. Every other letter is capitalized as usual.

## Example

```python
>>> sign_text("Şişli")
'ŞİŞLİ'
>>> sign_text(" Kadıköy ", 12)
'KADIKÖY 12'
```
