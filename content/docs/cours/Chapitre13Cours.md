---
title: "13. Listes chaînées"
weight: 11
---

# CHAPITRE 13 : Structures de données dynamiques : les listes chaînées

## Slides
{{<slides "https://he-arc.github.io/1242.1-Langage_C-SLIDES/13_ListesChainees.html">}}

[Version imprimable (faire CTRL+P)](https://he-arc.github.io/1242.1-Langage_C-SLIDES/13_ListesChainees.html?print-pdf)

## Exemples

### 13.01 : comment construire et afficher une liste chaînée de noms ?
Le module **`list.h`** contient à la fois les déclarations et les définitions : il est inclus une seule fois, par **`main.c`**.

<!-- SNIPPET:BEGIN source_file=list.h id=1242.1_Exemples_13_ListeChainee_list.h -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `list.h`**

```c
// This module contains all declarations AND definitions
#ifndef LIST_H
#define LIST_H

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define STRING_BUFFER_SIZE 100
char string_buffer[STRING_BUFFER_SIZE];

typedef struct node
{
	char name[20];
	struct node *ptr_next; // Need to use this form as typedef is not defined yet at that line
} Node;

void list_init(void);
void list_add_node(void);
void list_display(void);

void flush_stdin(void);

Node *ptr_first = NULL;
Node *ptr_last = NULL;

void list_init(void)
{
	char choice = 'Y';

	do
	{
		list_add_node();

		system("cls");
		printf("Add a new name (Y/N)? ");

		choice = getchar();
		flush_stdin();
	} while (toupper(choice) == 'Y');
}

void list_add_node(void)
{
	Node *elem = malloc(sizeof(Node));

	printf("Enter a new name: ");
	fgets(string_buffer, STRING_BUFFER_SIZE, stdin);
	// Check if we got a '\n'. If yes, remove trailing '\n'. If not, empty buffer
	if (strchr(string_buffer, '\n'))
	{
		string_buffer[strcspn(string_buffer, "\n")] = 0;
	}
	else
	{
		flush_stdin();
	}

	strcpy(elem->name, string_buffer);
	elem->ptr_next = NULL;

	if (ptr_last == NULL) // Is the list empty?
	{
		ptr_first = elem;
	}
	else
	{
		ptr_last->ptr_next = elem;
	}
	ptr_last = elem;
}

void list_display(void)
{
	Node *p = ptr_first;
	if (p == NULL)
	{
		printf("The list is empty\n");
	}
	else
	{
		printf("\nList content: \n");
		while (p != NULL)
		{
			printf("%s\n", p->name);
			p = p->ptr_next;
		}
	}
}

void flush_stdin()
{
	int c;
	do
	{
		c = getchar();
	} while (c != '\n' && c != EOF);
}
#endif
```
<!-- SNIPPET:END -->

<!-- SNIPPET:BEGIN source_file=main.c id=1242.1_Exemples_13_ListeChainee_main.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `main.c`**

```c
#include <stdio.h>
#include <stdlib.h>
#include <ctype.h>

// Header only library
#include "list.h"

int main(void)
{
	list_init();
	list_display();

	return 0;
}
```
<!-- SNIPPET:END -->

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o main.exe main.c
$ ./main.exe
Enter a new name: Anne
Add a new name (Y/N)? Y
Enter a new name: Blaise
Add a new name (Y/N)? Y
Enter a new name: Charles
Add a new name (Y/N)? N

List content:
Anne
Blaise
Charles
```

{{< a_noter >}}
Chaque nœud est ajouté **en fin de liste** (**`ptr_last`**) : les noms s'affichent dans l'ordre de saisie. **`system("cls")`** efface l'écran après chaque nom sous Windows ; la sortie ci-dessus montre toute la saisie.
{{< /a_noter >}}

## Exercices

### Exercice 1
Écrire un programme qui permet de gérer une liste chaînée.

1. Il faut insérer en début de liste les nombres saisis par l'utilisateur, ceci tant que le nombre entré est différent de 0. Il s’agit de créer un nouveau nœud pour chaque nombre.
Les nœuds sont toujours insérés en début de liste !
2. Afficher la liste.
3. Parcourir la liste et augmenter le contenu de chaque nœud de 1.
4. Effacer un à un les nœuds en début de liste de la liste et libérer la mémoire.
Utilisez un pointeur sur le premier nœud : `Node *ptr_first;`

### Exercice 2
Modifier le programme précédent de manière à insérer les nombres positifs en début de liste et les nombres négatifs en fin de liste.

**Indication :** utiliser un second pointeur qui pointe sur le dernier nœud et mettez ces deux pointeurs dans une structure qui corresponde à une liste (`List`).

```c
typedef struct list
{
  Node *ptr_first;
  Node *ptr_last;
} List;
```

Allouer dynamiquement une liste avec la fonction `list_init();`

**Exemple :**
```c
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
