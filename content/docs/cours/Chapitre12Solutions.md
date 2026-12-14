---
title: "Chapitre 12 : solutions"
draft: true
weight: 31
---
# Chapitre 12 : solutions

## Solutions exercices

### `1242.1_12.01_StructuresAndTypes`

<!-- SNIPPET:BEGIN source_file=Exercice1.c id=1242.1_Exercices_12.01_StructuresAndTypes_Exercice1.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `Exercice1.c`**

```c
#include <stdio.h>

// Declared outside any function, so that every function can use the type
struct sample
{
	int n;
	double x;
};

void display_sample(struct sample sample);
void reset_sample(struct sample *ptr_sample);

int main(void)
{
	struct sample sample = {13, -8.99};

	display_sample(sample);
	reset_sample(&sample);
	display_sample(sample);

	return 0;
}

void display_sample(struct sample sample)
{
	printf("n: %d\n", sample.n);
	printf("x: %lf\n", sample.x);
}

// The address is needed to modify the caller's variable
void reset_sample(struct sample *ptr_sample)
{
	ptr_sample->n = 0;
	ptr_sample->x = 0.0; // same as (*ptr_sample).x = 0.0;
}
```
<!-- SNIPPET:END -->

<!-- SNIPPET:BEGIN source_file=Exercice2.c id=1242.1_Exercices_12.01_StructuresAndTypes_Exercice2.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `Exercice2.c`**

```c
#include <stdio.h>

struct Person
{
	char *first_name;
	int age;
};

struct Family
{
	char *name;
	struct Person mother;
	struct Person father;
	struct Person daughter;
	struct Person son;
};

void display_total_age(struct Family family);
void add_one_year(struct Family *ptr_family);

int main(void)
{
	struct Family dupont = {
		"Dupont",
		{"Eva", 36},
		{"Jean", 38},
		{"Emma", 8},
		{"Kevin", 4},
	};

	display_total_age(dupont);
	add_one_year(&dupont);
	display_total_age(dupont);

	printf("The %s family uses %zu bytes\n", dupont.name, sizeof(dupont));

	return 0;
}

// The structure is copied: for a large structure, passing its address is faster
void display_total_age(struct Family family)
{
	int total_age = family.mother.age + family.father.age + family.daughter.age + family.son.age;
	printf("%s %d\n", family.name, total_age);
}

void add_one_year(struct Family *ptr_family)
{
	ptr_family->mother.age++;
	ptr_family->father.age++;
	ptr_family->daughter.age++;
	ptr_family->son.age++;
}
```
<!-- SNIPPET:END -->

<!-- SNIPPET:BEGIN source_file=Exercice3.c id=1242.1_Exercices_12.01_StructuresAndTypes_Exercice3.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `Exercice3.c`**

```c
#include <stdio.h>

typedef struct
{
	double real;
	double imaginary;
} ComplexTy;

ComplexTy read_complex(void);
ComplexTy add_complex(ComplexTy a, ComplexTy b);
ComplexTy subtract_complex(ComplexTy a, ComplexTy b);
void display_complex(ComplexTy c);

int main(void)
{
	ComplexTy c1, c2, result;

	c1 = read_complex();
	c2 = read_complex();

	result = add_complex(c1, c2);
	printf("\nSum of the two numbers        : ");
	display_complex(result);

	result = subtract_complex(c1, c2);
	printf("\nDifference of the two numbers : ");
	display_complex(result);

	return 0;
}

ComplexTy read_complex(void)
{
	const int nb_expected_values = 2;
	int status = 0;
	ComplexTy c;

	do
	{
		printf("Enter a complex number (r,i): ");
		status = scanf("(%lf,%lf)", &c.real, &c.imaginary);

		// Empty the rest of the line: fflush(stdin) is undefined behaviour
		int ch;
		do
		{
			ch = getchar();
		} while (ch != '\n' && ch != EOF);

		if (status != nb_expected_values)
		{
			printf("\a");
		}
	} while (status != nb_expected_values);

	return c;
}

ComplexTy add_complex(ComplexTy a, ComplexTy b)
{
	ComplexTy c;

	c.real = a.real + b.real;
	c.imaginary = a.imaginary + b.imaginary;

	return c;
}

ComplexTy subtract_complex(ComplexTy a, ComplexTy b)
{
	ComplexTy c;

	c.real = a.real - b.real;
	c.imaginary = a.imaginary - b.imaginary;

	return c;
}

void display_complex(ComplexTy c)
{
	printf("(%lf, %lf)\n", c.real, c.imaginary);
}
```
<!-- SNIPPET:END -->

### `1242.1_12.02_LinkedList` (exercice 5)

<!-- SNIPPET:BEGIN source_file=list.h id=1242.1_Exercices_12.02_LinkedList_list.h -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `list.h`**

```c
// Header-only module: declarations AND definitions
#ifndef LIST_H
#define LIST_H

#include <stdio.h>
#include <stdlib.h>

typedef struct node
{
	int value;
	struct node *ptr_next; // the typedef Node does not exist yet on this line
} Node;

typedef struct list
{
	Node *ptr_first;
	Node *ptr_last;
} List;

List list_init(void);
void list_display(List list);
void list_inc(List list);
void list_free(List *list);
void list_add_node(List *list, int value);

List list_init(void)
{
	List list = {NULL, NULL};
	const int nb_expected_values = 1;
	int status = 0;
	int value;

	printf("Enter numbers. Enter 0 to end the list.\n");

	do
	{
		status = scanf(" %d", &value);

		// Empty the rest of the line: fflush(stdin) is undefined behaviour
		int ch;
		do
		{
			ch = getchar();
		} while (ch != '\n' && ch != EOF);

		if (status != nb_expected_values)
		{
			printf("\a");
		}
		else if (value != 0)
		{
			list_add_node(&list, value);
		}
	} while (status != nb_expected_values || value != 0);

	return list;
}

void list_add_node(List *list, int value)
{
	Node *elem = malloc(sizeof(Node));
	if (elem == NULL)
	{
		return;
	}

	elem->value = value;
	elem->ptr_next = NULL;

	if (list->ptr_first == NULL)
	{
		list->ptr_first = elem;
		list->ptr_last = elem;
	}
	else if (value > 0)
	{
		elem->ptr_next = list->ptr_first;
		list->ptr_first = elem;
	}
	else
	{
		list->ptr_last->ptr_next = elem;
		list->ptr_last = elem;
	}
}

void list_display(List list)
{
	Node *p = list.ptr_first;
	while (p != NULL)
	{
		printf("%d ", p->value);
		p = p->ptr_next;
	}
	printf("\n");
}

void list_inc(List list)
{
	Node *p = list.ptr_first;
	while (p != NULL)
	{
		p->value++;
		p = p->ptr_next;
	}
}

void list_free(List *list)
{
	Node *current = list->ptr_first;
	while (current != NULL)
	{
		Node *next = current->ptr_next;
		free(current);
		current = next;
	}

	list->ptr_first = NULL;
	list->ptr_last = NULL;
}
#endif
```
<!-- SNIPPET:END -->

<!-- SNIPPET:BEGIN source_file=main.c id=1242.1_Exercices_12.02_LinkedList_main.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `main.c`**

```c
#define _CRT_SECURE_NO_WARNINGS 1
#include "list.h"

int main(void)
{
	List list = list_init();
	list_display(list);
	list_inc(list);
	list_display(list);
	list_free(&list);
	list_display(list);

	return 0;
}
```
<!-- SNIPPET:END -->
