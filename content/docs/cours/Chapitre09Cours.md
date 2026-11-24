---
title: "9. Pointeurs"
weight: 1
---

# CHAPITRE 9 : Pointeurs

## Slides
{{<slides "https://he-arc.github.io/1242.1-Langage_C-SLIDES/09_Pointeurs.html">}}

[Version imprimable (faire CTRL+P)](https://he-arc.github.io/1242.1-Langage_C-SLIDES/09_Pointeurs.html?print-pdf)

## Squelette à remplir
{{<a_faire>}}
Remplir le squelette suivant au fur et à mesure du cours.
{{</a_faire>}}
<!-- SNIPPET:BEGIN source_file=chap9.c id=1242.1_Skeletons_09_chap9.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `chap9.c`**

```c
#include <stdio.h>

// CHAPTER 9

int main(void)
{
	// Create variables, and print their address in memory

	// Declare 3 pointers on the same row
	// => remove the `*` in front of 2 last ones => check the type of the created variables.

	// Declare variables, then assign their address in memory to a pointer and print them.

	// Print the content of the variables pointed to by the previous pointers.

	// Assign a new value to variables using pointers only.

	// Write the expressions from the slide "9.2 Exemples", and check they are equivalent.

	// Declare a pointer initialized to NULL (C23: nullptr), and test it before using it.

	// Write Swap function.

	// Create an array and print its address, and the addresses of its elements.

	// Recopy all versions of mystrcpy from the course

	// Traverse an array with a pointer (p++), then print the difference between two pointers.


	return 0;
}
```
<!-- SNIPPET:END -->

## Exemples

### 09.01 : comment obtenir l'adresse d'une variable et la modifier avec un pointeur ?
<!-- SNIPPET:BEGIN source_file=01_Addresses_and_Dereferencing.c id=1242.1_Exemples_09.01_Pointers_01_Addresses_and_Dereferencing.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `01_Addresses_and_Dereferencing.c`**

```c
#include <stdio.h>

int main(void)
{
	// 1) ADDRESS OF A VARIABLE
	int x = 10;
	double y = 2.5;
	printf("x = %d, &x = %p\n", x, (void *)&x);
	printf("y = %.1lf, &y = %p\n", y, (void *)&y);

	// 2) DECLARATION
	// A pointer stores the address of a variable of the given type.
	int *px = &x;
	double *py = &y;
	printf("px = %p\n", (void *)px);
	printf("py = %p\n", (void *)py);

	// 3) DEREFERENCING: READ
	printf("*px = %d, *py = %.1lf\n", *px, *py);

	// 4) DEREFERENCING: WRITE
	*px = 20;
	*py = *py * 2;
	printf("x = %d, y = %.1lf\n", x, y);

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 01_Addresses_and_Dereferencing.exe 01_Addresses_and_Dereferencing.c
$ ./01_Addresses_and_Dereferencing.exe
x = 10, &x = 000000C7389FFE6C
y = 2.5, &y = 000000C7389FFE60
px = 000000C7389FFE6C
py = 000000C7389FFE60
*px = 10, *py = 2.5
x = 20, y = 5.0
```
<p class="run-info">Compiled and executed on 2026-11-18 20:23 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
**`&x`** donne l'adresse de **`x`**, **`px`** la mémorise et **`*px`** accède à la variable pointée, en lecture comme en écriture : **`*px = 20;`** modifie **`x`**. Les adresses affichées changent d'une exécution à l'autre, et leur format avec **`%p`** dépend du compilateur et de la plateforme.
{{< /a_noter >}}

### 09.02 : comment échanger les valeurs de deux variables avec une fonction ?
<!-- SNIPPET:BEGIN source_file=02_Swap.c id=1242.1_Exemples_09.01_Pointers_02_Swap.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `02_Swap.c`**

```c
#include <stdio.h>

void swap(int *a, int *b)
{
	int tmp = *a;
	*a = *b;
	*b = tmp;
}

int main(void)
{
	int u = 20, v = 40;
	printf("u = %d v = %d\n", u, v);     //   -> u = 20 v = 40
	swap(&u, &v);
	printf("u = %d v = %d\n", u, v);     //   -> u = 40 v = 20

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 02_Swap.exe 02_Swap.c
$ ./02_Swap.exe
u = 20 v = 40
u = 40 v = 20
```
<p class="run-info">Compiled and executed on 2026-11-18 20:23 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
La fonction reçoit les adresses de **`u`** et **`v`** (**`&u`**, **`&v`**) : avec **`*a`** et **`*b`**, elle modifie directement les variables de **`main`**.
{{< /a_noter >}}

### 09.03 : quelles sont les différences entre un tableau et un pointeur ?
<!-- SNIPPET:BEGIN source_file=03_Arrays_vs_Pointers.c id=1242.1_Exemples_09.01_Pointers_03_Arrays_vs_Pointers.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `03_Arrays_vs_Pointers.c`**

```c
#include <stdio.h>

// This example highlights the most important differences between arrays and pointers in C.

int main(void)
{
	// 1) SIZE
	// The size of a pointer is 8 bytes on a 64-bit platform.
	// The size of an array is nb_elements * size_of_each_element bytes.
	int array1[5] = {1, 2, 3, 4, 5};
	int *pointer1 = array1;
	printf("sizeof(array1) = %zu\n", sizeof(array1));
	printf("sizeof(pointer1) = %zu\n", sizeof(pointer1));

	// 2) POINTER ARITHMETIC
	// Pointer arithmetic with arrays: OK
	printf("*(array1 + 1) = %d\n", *(array1 + 1));
	printf("*(pointer1 + 1) = %d\n", *(pointer1 + 1));
	// OK with pointers
	printf("*(pointer1++) = %d\n", *(pointer1++));
	// BUT, we cannot change the array1 itself
	// error: lvalue required as increment operand
	// printf("*(array1++) = %d\n", *(array1++));

	// 3) TYPE-RELATED DIFFERENCES
	// An array allocates the needed space, a pointer does not.
	// => We cannot have empty arrays, while we can have pointers pointing to "nothing"
	void *nothing_to_see_here = NULL;
	printf("nothing_to_see_here is %s\n", nothing_to_see_here == NULL ? "NULL" : "not NULL");

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 03_Arrays_vs_Pointers.exe 03_Arrays_vs_Pointers.c
$ ./03_Arrays_vs_Pointers.exe
sizeof(array1) = 20
sizeof(pointer1) = 8
*(array1 + 1) = 2
*(pointer1 + 1) = 2
*(pointer1++) = 1
nothing_to_see_here is NULL
```
<p class="run-info">Compiled and executed on 2026-11-18 20:23 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
**`sizeof(array1)`** donne la taille du tableau entier (5 **`int`** de 4 octets), **`sizeof(pointer1)`** celle d'une adresse (8 octets ici).
{{< /a_noter >}}

### 09.04 : peut-on affecter une nouvelle chaîne à un tableau passé en paramètre ?
<!-- SNIPPET:BEGIN source_file=04_Assign_to_array.c id=1242.1_Exemples_09.01_Pointers_04_Assign_to_array.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `04_Assign_to_array.c`**

```c
#include <stdio.h>

void assign_to_array(char string[])
{
	string = "Hello after assignment";
	printf("%s\n", string);
}

int main(void)
{
	char string[30] = "Hello before assignment";

	printf("%s\n", string);
	assign_to_array(string);
	printf("%s\n", string);

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 04_Assign_to_array.exe 04_Assign_to_array.c
$ ./04_Assign_to_array.exe
Hello before assignment
Hello after assignment
Hello before assignment
```
<p class="run-info">Compiled and executed on 2026-11-18 20:23 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
Dans la fonction, **`string`** est un pointeur, copie de l'adresse du tableau : l'affectation change cette copie, pas le tableau de **`main`**, qui contient toujours **`Hello before assignment`**.
{{< /a_noter >}}

### 09.05 : comment écrire sa propre version de `strcpy()` ?
<!-- SNIPPET:BEGIN source_file=05_Mystrcpy.c id=1242.1_Exemples_09.01_Pointers_05_Mystrcpy.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `05_Mystrcpy.c`**

```c
#include <stdio.h>

#define SIZE 20

// 1) ARRAY NOTATION
void mystrcpy_v1(char *ptrCh1, const char *ptrCh2)
{
	int i = 0;
	while ((ptrCh1[i] = ptrCh2[i]) != '\0')
	{
		i++;
	}
}

// 2) POINTER NOTATION, WITH AN INDEX
void mystrcpy_v2(char *ptrCh1, const char *ptrCh2)
{
	int i = 0;
	while ((*(ptrCh1 + i) = *(ptrCh2 + i)) != '\0')
	{
		i++;
	}
}

// 3) THE POINTERS MOVE, NO INDEX NEEDED
void mystrcpy_v3(char *ptrCh1, const char *ptrCh2)
{
	while ((*ptrCh1 = *ptrCh2) != '\0')
	{
		ptrCh1++;
		ptrCh2++;
	}
}

// 4) COPY AND INCREMENT IN THE CONDITION
// Short form: while (*ptrCh1++ = *ptrCh2++);
// gcc -Wall rejects it (-Wparentheses): the comparison has to be explicit.
void mystrcpy_v4(char *ptrCh1, const char *ptrCh2)
{
	while ((*ptrCh1++ = *ptrCh2++) != '\0')
		;
}

int main(void)
{
	char copy[SIZE];

	mystrcpy_v1(copy, "version 1");
	printf("%s\n", copy);

	mystrcpy_v2(copy, "version 2");
	printf("%s\n", copy);

	mystrcpy_v3(copy, "version 3");
	printf("%s\n", copy);

	mystrcpy_v4(copy, "version 4");
	printf("%s\n", copy);

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 05_Mystrcpy.exe 05_Mystrcpy.c
$ ./05_Mystrcpy.exe
version 1
version 2
version 3
version 4
```
<p class="run-info">Compiled and executed on 2026-11-18 20:23 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
Les quatre versions font la même copie, caractère **`'\0'`** compris : avec un indice (**`ptrCh1[i]`**, puis **`*(ptrCh1 + i)`**), puis en déplaçant les pointeurs eux-mêmes. La forme courte des slides, **`while (*ptrCh1++ = *ptrCh2++);`**, est refusée par la commande du cours (**`-Wparentheses`**) : la comparaison avec **`'\0'`** est donc écrite explicitement.
{{< /a_noter >}}

{{< attention >}}
Comme **`strcpy()`**, ces fonctions ne vérifient pas la taille du tableau de destination : il doit pouvoir contenir la chaîne et son **`'\0'`**.
{{< /attention >}}

### 09.06 : comment parcourir un tableau avec un pointeur ?
<!-- SNIPPET:BEGIN source_file=06_Pointer_Arithmetic.c id=1242.1_Exemples_09.01_Pointers_06_Pointer_Arithmetic.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `06_Pointer_Arithmetic.c`**

```c
#include <stdio.h>

#define SIZE 4

int main(void)
{
	int t[SIZE] = {10, 11, 12, 13};

	// 1) INCREMENT AND COMPARISON
	// t + SIZE points one past the last element: it can be compared, never dereferenced.
	for (int *p = t; p < t + SIZE; p++)
	{
		printf("%d ", *p);
	}
	printf("\n");

	// 2) DIFFERENCE
	// The result is a number of elements, not a number of bytes.
	int *p = t;
	printf("&t[3] - p = %td\n", &t[3] - p);
	p++;
	printf("&t[3] - p = %td\n", &t[3] - p);
	printf("p - &t[3] = %td\n", p - &t[3]);

	// 3) VALIDITY
	// Pointer arithmetic is only defined inside one array, up to one past its end.
	// int *q = t + SIZE + 1;   // undefined behavior

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 06_Pointer_Arithmetic.exe 06_Pointer_Arithmetic.c
$ ./06_Pointer_Arithmetic.exe
10 11 12 13 
&t[3] - p = 3
&t[3] - p = 2
p - &t[3] = -2
```
<p class="run-info">Compiled and executed on 2026-11-18 20:23 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
**`p++`** avance d'un élément, pas d'un octet, et **`&t[3] - p`** donne un nombre d'éléments : son type est **`ptrdiff_t`** (**`<stddef.h>`**), qui s'affiche avec **`%td`**. Comparer deux pointeurs (**`p < t + SIZE`**) revient à comparer leurs positions dans le tableau.
{{< /a_noter >}}

{{< attention >}}
Un pointeur doit rester dans son tableau, ou juste après le dernier élément (**`t + SIZE`**, à comparer mais jamais à déréférencer). Au-delà, le comportement est indéfini, même sans déréférencer le pointeur.
{{< /attention >}}

## Exercices

### Exercice 1
Quelles sont les valeurs finales des variables **`a`**, **`b`** et **`c`** après exécution des deux séquences de programmes suivantes :

#### A
```c
int a, b, c, *ptr;
ptr = &a;
*ptr = 4;
b = a + 5;
ptr = &b;
c = *ptr;
``` 

#### B
```c
char a, b, c, *ptr;
a = b = 3;
ptr = &a;
c = *ptr += 2;
ptr = &c;
++(*ptr);
```

### Exercice 2
Si **`champ`** représente un tableau et si **`ptr`** est un pointeur du même type, pourquoi les instructions **`ptr = champ;`** et **`ptr = &champ[0];`** sont-elles équivalentes ?

### Exercice 3
Trouver les erreurs ou les incohérences figurant dans les deux extraits de programmes suivant :

#### A
```c
char x[] = "abcd";
char y[] = "efgh";
char *ptr = x;
x = y;
y = ptr;
```

#### B
```c
int nombre1, nombre2;
int *ptr = &nombre1;
ptr = 25;
nombre2 = ptr + 6;
ptr = &nombre2;
```

### Exercice 4
Un programme C contient les instructions suivantes :

```c
char *pc, c[10];
int *pi1, *pi2, i1[10], i2 = 7;
float *pf1, *pf2, f1[10], f2 = 3.14;
pc = c;
pi1 = i1;
pi2 = &i2;
pf1 = f1;
pf2 = &f2;
pc += 6;
pi1 += 6;
pf1 += 6;
*pf2 += 5;
*pi2 -= 2;
pi1 -= *pi2;
```
On suppose que **`c`** se trouve à l'adresse **`900`**, **`i1`** à l'adresse **`1000`**, **`i2`** à l'adresse **`1100`**, **`f1`** à l'adresse **`1200`** et **`f2`** à l'adresse **`1300`**.

Pour chacune des 11 instructions ci-dessus, donner la valeur assignée au membre de gauche.
Expliquer chacune de vos réponses.

### Exercice 5
Soit le programme ci-dessous.
Supposons que la variable **`a`** se trouve à l'adresse **`0x0012ff88`**, la variable **`ptr1`** à l'adresse **`0x0012ff84`** et la variable **`ptr2`** à l'adresse **`0x0012ff80`**.

```c
#include <stdio.h>
#include <stdlib.h>

int main (void)
{
int a = 1 ;
int* ptr1 ;
int** ptr2 ;
ptr1 = &a ;
ptr2 = &ptr1 ;
printf("&a : %p\n", &a);
printf("a : %d\n", a);
printf("&ptr1 : %p\n", &ptr1);
printf("ptr1 : %p\n", ptr1);
printf("*ptr1 : %d\n", *ptr1);
printf("&ptr2 : %p\n", &ptr2);
printf("ptr2 : %p\n", ptr2);
printf("*ptr2 : %p\n", *ptr2);
printf("**ptr2: %d\n", **ptr2);
system("pause");
return 0;
}
```

Quelle sera la sortie de ce programme ?

### Exercice 6
Écrire une fonction **`ch09_ex06_CopyArrays()`** qui prend 2 tableaux d'entiers (et leur taille) en paramètre et qui ajoute les éléments de **`B`** à la fin de **`A`**.

{{< attention >}}
Il faut utiliser le formalisme pointeur quand c'est possible.
{{< /attention >}}

{{< a_noter>}}
Pour tester la fonction, on peut par exemple créer un tableau **`A`** de 10 entiers, un tableau **`B`** de 4 entiers, puis appeler **`ch09_ex06_CopyArrays()`** en considérant que **`A`** n'a que 4 éléments.
{{< /a_noter>}}

**Exemple**

Avec les tableaux suivants :
```c
int A[] = {1, 2, 3, 4, 0, 0, 0, 0, 0, 0};
int B[] = {11, 12, 13, 14};
```
alors après l'appel à **`ch09_ex06_CopyArrays(A, 4, B, 4)`**, **`A`** devient **`{1, 2, 3, 4, 11, 12, 13, 14, 0, 0}`**.

### Exercice 7
**`ptr`** est un pointeur sur une variable de type entier.
Initialement **`ptr`** pointe sur la base d'un tableau d'entiers.
Quel élément du tableau est référencé par chacune des trois expressions suivantes :

#### A
```c
ptr[1]
```

#### B
```c
*(ptr+1) 
```

#### C
```c
*(++ptr)
```

Laquelle de ces trois opérations modifie le pointeur ?

### Exercice 8
Trouver l'erreur qui se cache dans la séquence de programme suivante :

```c
int tablo[20], *ptr = tablo, n;
for (n = 0; n < 20; --n) *(ptr++) = 2;
```

### Exercice 9
Soit le programme suivant :

```c
#include <stdio.h>

int lectureTaille( float * );
int main(void)
{
 float tableau[ 20 ];
 printf("La taille du tableau en octets est %d"
 "\nLa taille renvoyée par lectureTaille est %d\n",
 sizeof( tableau ),
 lectureTaille( tableau ));
 return 0 ;
}
int lectureTaille( float *ptr )
{
 return sizeof( ptr );
}
```

Quelle sera sa sortie ?

### Exercice 10
Écrire une fonction **`ch09_ex10_Swap()`** qui échange le contenu de 2 variables entières définies dans le programme principal.

{{< attention >}}
Il faut bien choisir le type des arguments de la fonction **`ch09_ex10_Swap()`**.
{{< /attention >}}

**Exemple :**
Avec les définitions suivantes :
```c
int a = 5, b = 10;
```

la sortie après l'appel à **`ch09_ex10_Swap()`** doit être :

```terminal
Before: a: 5, b: 10
After:  a: 10, b: 5
```

### Exercice 11
Soit le programme suivant :

```c
int main(void)
 {
 int A = 1;
 int B = 2;
 int C = 3;
 int *P1, *P2;
 P1 = &A;
 P2 = &C;
 *P1 = (*P2)++;
 P1 = P2;
 P2 = &B;
 *P1 -= *P2;
 ++(*P2);
 *P1 *= *P2;
 A = ++(*P2) * *P1;
 P1 = &A;
 *P2 = *P1 /= *P2;
 return 0;
 }
```

Compléter le tableau ci-dessous pour chaque instruction du programme.

| |**`A`**|**`B`**|**`C`**|**`P1`**|**`P2`**|
| --- | --- | --- | --- | --- | --- |
|**`Initialisation`**|`1`|`2`|`3`|`?`|`?`|
|**`P1 = &A`**|`1`|`2`|`3`|`&A`|`?`|
|**`P2 = &C`**|`1`|`2`|`3`|`&A`||
|**`*P1 = (*P2)++`**||||||
|**`P1 = P2`**||||||
|**`P2 = &B`**||||||
|**`*P1 -= *P2`**||||||
|**`++(*P2)`**||||||
|**`*P1 *= *P2`**||||||
|**`A = ++(*P2) * *P1`**||||||
|**`P1 = &A`**||||||
|**`*P2 = *P1 /= *P2`**||||||


### Exercice 12
Soit **`p`** un pointeur qui 'pointe' sur un tableau **`a`** :

```c
int a[] = {12, 23, 34, 45, 56, 67, 78, 89, 90};
int *p;
p = a;
```
Quelles valeurs ou adresses fournissent les expressions suivantes :

a) **`*p + 2`**

b) **`*(p+2)`**

c) **`&a[4] - 3`**

d) **`a + 3`**

e) **`&a[7] - p`**

f) **`p + (*p - 10)`**

g) **`*(p + *(p+8) - a[7])`**

Pour une valeur, on écrira par exemple **`90`**.
Pour une adresse, on écrira par exemple l'adresse de la composante: **`A[8]`**

<!-- ARGOS:BEGIN -->
<!-- GENERATED by tools/argos_sections.py — DO NOT EDIT. -->

## ARGOS

Exercices d'auto-évaluation **[ARGOS]({{< relref "/docs/cours/ARGOS" >}})** à faire après ce chapitre (🟢 facile, 🟡 moyen, 🔴 difficile) :

- 🟢 [0034 — Reset](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0034_Reset/README.fr.md)
- 🟢 [0182 — String Via Ptr](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0182_StringViaPtr/README.fr.md)
- 🟢 [0183 — Count Via Ptr](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0183_CountViaPtr/README.fr.md)
- 🟢 [0033 — Swap Ptr](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0033_SwapPtr/README.fr.md)
- 🟢 [0110 — Minmax](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0110_Minmax/README.fr.md)
- 🟢 [0190 — Reverse Inplace Ptr](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0190_ReverseInplacePtr/README.fr.md)
- 🟡 [0035 — Reset Pointer](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0035_ResetPointer/README.fr.md)
- 🟡 [0184 — Deref Modify](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0184_DerefModify/README.fr.md)
- 🟡 [0185 — Array Sum Ptr](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0185_ArraySumPtr/README.fr.md)
- 🟡 [0186 — Find Max Ptr](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0186_FindMaxPtr/README.fr.md)
- 🟡 [0188 — Reverse Array Ptr](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0188_ReverseArrayPtr/README.fr.md)
- 🟡 [0189 — Pointer Compare](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0189_PointerCompare/README.fr.md)
- 🟡 [0032 — Copy Arrays](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0032_CopyArrays/README.fr.md)
- 🟡 [0111 — Div Mod](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0111_DivMod/README.fr.md)
- 🟡 [0114 — Accumulate Stats](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0114_AccumulateStats/README.fr.md)
- 🟡 [0115 — Clamp Inplace](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0115_ClampInplace/README.fr.md)
- 🟡 [0192 — Array Slice](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0192_ArraySlice/README.fr.md)

<!-- ARGOS:END -->
