## Найденные ошибки и их исправления

###get_age
```python
self.yob - now.year 
```
Нужно было поменять местами

###set_name

```python
self.name = self.name 
```
присваивает своё имя самой себе

###set_address

вместо присвоения происходит сравнение

###is_homeless

```python
return address is None 
```
даже если адрес не задан, self.address — это пустая строка, а не None, в результате метод всегда возвращает False