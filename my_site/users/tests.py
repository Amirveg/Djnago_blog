from django.test import TestCase
from django.utils.text import slugify

#Сохранения данных с внешним ключом
# a = Post(title='second', content = 'lorem lorem lorem', author=User.objects.get(id=1))
# a.save()


#Сохранения данных первый способ
# a = test(title='first', name='lorem lorem lorem')
# a.save()


#Сохранения данных второй способ
# test.objects.create(title='second', name='lorem lorem lorem lorem')



#Чтение всех элементов из таблицы
# a = test.objects.all()
# for i in a:
#     print(i.title)


# a = User.objects.get(id=1)
# print(a)


# <form action="" method="post" novalidate>
#     {% csrf_token %}
#      {{ form.as_p }}
#     <button>Отправить</button>
# </form>




# db = test.objects.all()
# for i in db:
#     if i.id == 7:
#         print('запись найдена')
#     else:
#         print('не найдено')



# db = test.objects.filter(id__gt=9)
# for i in db:
#     print(i.title)


