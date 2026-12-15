---
title: "12. Listes chaînées"
weight: 11
---

# CHAPITRE 12 : Listes chaînées

## Slides
{{<slides "https://he-arc.github.io/1242.1-Langage_C-SLIDES/12_ListesChainees.html">}}

[Version imprimable (faire CTRL+P)](https://he-arc.github.io/1242.1-Langage_C-SLIDES/12_ListesChainees.html?print-pdf)

## Squelette à remplir
{{<a_faire>}}
Remplir le squelette suivant au fur et à mesure du cours.
{{</a_faire>}}
<!-- SNIPPET:BEGIN source_file=chap12.c id=1242.1_Skeletons_12_chap12.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `chap12.c`**

```c
#include <stdio.h>
#include <stdlib.h>

// CHAPTER 12
int main(void)
{
	// 1) Declare a pointer to a structure.
	// Access its members with the -> operator and with (*ptr).member

	// 2) Pass a structure to a function by value, then by address.
	// Check which version can modify the structure.

	// 3) Write a function that allocates a structure with malloc and returns its address

	// 4) Declare a node structure that points to the next node, using typedef

	// 5) Create and experiment with enums, with and without typedef

	// 6) Linked list: set the pointer to the first node to NULL

	// 7) Add a few nodes at the beginning of the list

	// 8) Display the list

	// 9) Free all the nodes

	return 0;
}
```
<!-- SNIPPET:END -->

## Exemples

### 12.01 : peut-on retourner l'adresse d'une structure locale ?
<!-- SNIPPET:BEGIN source_file=main.c id=1242.1_Exemples_12.01_StructureReturn_main.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `main.c`**

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct patient_file
{
	char name[25];
	int age;
	double height, weight;
};

// 2 functions returning an address to a structure:
struct patient_file *function1(void);
struct patient_file *function2(void);

int main(void)
{
	struct patient_file *ptr_patient_a;
	struct patient_file *ptr_patient_b;

	ptr_patient_a = function1();
	printf("%s\n", ptr_patient_a->name);

	ptr_patient_b = function2();
	printf("%s\n", ptr_patient_b->name);

	//int a,b=12,c[100]={1,1,1,1,1,1};    // to force having new variables in the stack
	printf("%s\n", ptr_patient_b->name);

	free(ptr_patient_a);

	return 0;
}

struct patient_file *function1(void)
{
	struct patient_file *ptr;
	ptr = malloc(sizeof(struct patient_file));
	strcpy(ptr->name, "maFonction");

	// CORRECT: returns a pointer to a variable dynamically allocated
	//    => so it stays in memory after we returned
	return ptr;
}

struct patient_file *function2(void)
{
	struct patient_file patient = { "Dupont", 25, 180.0, 85.0 };
	struct patient_file *ptr;
	ptr = &patient;
	printf("%s\n", ptr->name);

	// WRONG: returns a pointer to a variable automatically allocated
	//    => the variable is deleted just after we returned
	//    => we have a pointer pointing to some meaningless memory now!
	// gcc: warning: function returns address of local variable [-Wreturn-local-addr]
	// MSVC: warning C4172: returning address of local variable or temporary: patient
	// return &patient;
	return ptr;
}
```
<!-- SNIPPET:END -->

{{< attention >}}
**`function2`** retourne l'adresse de **`patient`**, une variable locale qui n'existe plus après le retour de la fonction. Lire **`ptr_patient_b->name`** dans **`main`** est un comportement indéfini (UB) : l'affichage change d'une exécution à l'autre, c'est pourquoi cet exemple n'est pas exécuté ici. **`function1`**, elle, retourne l'adresse d'une structure allouée avec **`malloc`** (chapitre 10), qui reste valide jusqu'au **`free`**.
{{< /attention >}}

### 12.02 : comment construire et afficher une liste chaînée de noms ?
Le module **`list`** est séparé en deux fichiers (chapitre 07) : **`list.h`** déclare le type **`Node`** et les fonctions, **`list.c`** les définit. Les pointeurs **`ptr_first`** et **`ptr_last`** sont **`static`** : seules les fonctions de **`list.c`** y ont accès.

<!-- SNIPPET:BEGIN source_file=list.h id=1242.1_Exemples_12.02_ListeChainee_list.h -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `list.h`**

```c
#ifndef LIST_H
#define LIST_H

#define NAME_SIZE 20

typedef struct node
{
	char name[NAME_SIZE];
	struct node *ptr_next; // Need to use this form as typedef is not defined yet at that line
} Node;

bool list_init(void);
bool list_add_node(void);
void list_display(void);
void list_free(void);

#endif
```
<!-- SNIPPET:END -->

<!-- SNIPPET:BEGIN source_file=list.c id=1242.1_Exemples_12.02_ListeChainee_list.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `list.c`**

```c
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "list.h"

static Node *ptr_first = NULL;
static Node *ptr_last = NULL;

static void flush_stdin(void);

bool list_init(void)
{
	int choice;

	do
	{
		if (!list_add_node())
		{
			return false;
		}

		printf("Add a new name (Y/N)? ");
		choice = getchar();
		if (choice != '\n')
		{
			flush_stdin();
		}
	} while (toupper(choice) == 'Y');

	return true;
}

bool list_add_node(void)
{
	Node *elem = malloc(sizeof(Node));
	if (elem == NULL)
	{
		printf("ERROR: not enough memory!\n");
		return false;
	}

	printf("Enter a new name: ");
	if (fgets(elem->name, sizeof(elem->name), stdin) == NULL)
	{
		free(elem);
		return false;
	}
	// Check if we got a '\n'. If yes, remove trailing '\n'. If not, the name was too long: empty buffer
	if (strchr(elem->name, '\n'))
	{
		elem->name[strcspn(elem->name, "\n")] = 0;
	}
	else
	{
		flush_stdin();
	}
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

	return true;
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

void list_free(void)
{
	Node *p = ptr_first;
	while (p != NULL)
	{
		// Save the next node first: after free(p), reading p->ptr_next is undefined behavior
		Node *next = p->ptr_next;
		free(p);
		p = next;
	}
	ptr_first = NULL;
	ptr_last = NULL;
}

static void flush_stdin(void)
{
	int c;
	do
	{
		c = getchar();
	} while (c != '\n' && c != EOF);
}
```
<!-- SNIPPET:END -->

<!-- SNIPPET:BEGIN source_file=main.c id=1242.1_Exemples_12.02_ListeChainee_main.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `main.c`**

```c
#include <stdlib.h>

#include "list.h"

int main(void)
{
	if (!list_init())
	{
		list_free();
		return EXIT_FAILURE;
	}
	list_display();
	list_free();

	return 0;
}
```
<!-- SNIPPET:END -->

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o main.exe main.c list.c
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
Chaque nœud est ajouté **en fin de liste** (**`ptr_last`**) : les noms s'affichent dans l'ordre de saisie. **`fgets`** lit directement dans **`elem->name`**, avec sa taille : un nom trop long est tronqué à 19 caractères et le reste de la ligne est vidé par **`flush_stdin`**. Si **`malloc`** échoue, **`list_add_node`** retourne **`false`** et **`main`** quitte avec **`EXIT_FAILURE`** ; dans tous les cas, **`list_free`** libère chaque nœud avant la fin.
{{< /a_noter >}}

## Exercices

### Exercice 1
Compléter le programme suivant :

```c
#include <stdio.h>

// Declared outside any function, so that every function can use the type
struct sample
{
	int n;
	double x;
};

// TODO: function prototypes

int main(void)
{
	// TODO: declare a variable sample and initialize it

	display_sample(sample);
	// TODO: pass sample so that it can be modified
	reset_sample(...);
	display_sample(sample);

	return 0;
}

// TODO: function definitions
```

- Écrire une fonction **`display_sample`** qui affiche les différents champs de la structure passée en argument.
- Écrire une fonction **`reset_sample`** qui remet à zéro les 2 champs d'une structure de ce type.
La transmission de l'argument doit se faire par adresse.

### Exercice 2
{{< attention >}}
Il ne faut pas utiliser de variables globales !
{{< /attention >}}

a) Déclarer les structures **`Person`** et **`Family`** adéquates pour mémoriser les informations suivantes :
- Nom de famille
- Mère (*)
- Père (*)
- Fille (*)
- Fils (*)

(*) **`Person`** ayant un prénom et un âge (entier)

b) Déclarer une variable pour la famille Dupont et l'initialiser d'après cette photo de famille :
{{< figure src="/images/FamilleDupont.png#center" >}}

c) Réaliser et tester une fonction **`display_total_age`** qui affichera la somme des âges des membres d'une famille.

**Exemple :**
```terminal
Dupont 86
```

d) Écrire une fonction **`add_one_year`** qui ajoute un an à chacun des membres d'une famille. Vérifier son bon fonctionnement dans un programme.

e) Afficher la taille en octets de la variable représentant la famille Dupont.

{{< notion_avancee >}}
f) Réaliser un nouveau projet avec une famille composée d'une mère, d'un père et d'un nombre variable d'enfants auxquels on accèdera par un tableau de pointeurs. Écrire et tester deux fonctions : **`add_child(...)`** et **`display_family(...)`**
{{< /notion_avancee >}}

### Exercice 3
Compléter le programme donné suivant :

```c
#include <stdio.h>

// TODO: declarations and prototypes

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

// TODO: definitions
```

- Définir le type `ComplexTy` avec 2 membres de type `double` : `real` et `imaginary`.
- Écrire le code avec `scanf` pour que la saisie d'un nombre complexe ne se fasse qu'au format `(r,i)` et l'encapsuler dans une fonction `read_complex`.
- Ajouter les fonctions `add_complex` et `subtract_complex`, qui calculent la somme et la différence de deux nombres complexes.
- Implémenter une fonction `display_complex(…)` pour afficher un nombre complexe sous la forme `(r, i)`, partie réelle et partie imaginaire.

{{< a_noter >}}
On demande d'écrire les déclarations et les fonctions manquantes.
{{< /a_noter >}}

### Exercice 4
Écrire un programme qui permet de gérer une liste chaînée.

1. Il faut insérer en début de liste les nombres saisis par l'utilisateur, ceci tant que le nombre entré est différent de 0. Il s’agit de créer un nouveau nœud pour chaque nombre.
Les nœuds sont toujours insérés en début de liste !
2. Afficher la liste.
3. Parcourir la liste et augmenter le contenu de chaque nœud de 1.
4. Effacer un à un les nœuds en début de liste et libérer la mémoire.
Utilisez un pointeur sur le premier nœud : `Node *ptr_first;`

### Exercice 5
Modifier le programme précédent de manière à insérer les nombres positifs en début de liste et les nombres négatifs en fin de liste.

**Indication :** utiliser un second pointeur qui pointe sur le dernier nœud et mettre ces deux pointeurs dans une structure qui corresponde à une liste (`List`).

```c
typedef struct list
{
	Node *ptr_first;
	Node *ptr_last;
} List;
```

La fonction `list_init()` crée une liste vide, y ajoute les nombres saisis et retourne la `List` (par valeur). Les nœuds, eux, sont alloués dynamiquement. `list_free` reçoit l'adresse de la liste, pour libérer les nœuds et remettre ses deux pointeurs à `NULL`.

**Exemple :**
```c
int main(void)
{
	List list = list_init();
	list_display(list);
	list_inc(list);
	list_display(list);
	list_free(&list);
	list_display(list); // empty list

	return 0;
}
```

<!-- ARGOS:BEGIN -->
<!-- GENERATED by tools/argos_sections.py — DO NOT EDIT. -->

## ARGOS

Exercices d'auto-évaluation **[ARGOS]({{< relref "/docs/cours/ARGOS" >}})** à faire après ce chapitre (🟢 facile, 🟡 moyen, 🔴 difficile) :

- 🟡 [0265 — Temperature List Create](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0265_TemperatureListCreate/README.fr.md)
- 🟡 [0266 — Grade List Update](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0266_GradeListUpdate/README.fr.md)
- 🔴 [0275 — Student List Delete](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0275_StudentListDelete/README.fr.md)

<!-- ARGOS:END -->
