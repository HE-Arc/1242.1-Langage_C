---
title: "10. Allocation dynamique"
weight: 11
---

# CHAPITRE 10 : Allocation dynamique de mémoire

## Slides
{{<slides "https://he-arc.github.io/1242.1-Langage_C-SLIDES/10_AllocationDynamique.html">}}

[Version imprimable (faire CTRL+P)](https://he-arc.github.io/1242.1-Langage_C-SLIDES/10_AllocationDynamique.html?print-pdf)

## Squelette à remplir
{{<a_faire>}}
Remplir le squelette suivant au fur et à mesure du cours.
{{</a_faire>}}
<!-- SNIPPET:BEGIN source_file=chap10.c id=1242.1_Skeletons_10_chap10.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `chap10.c`**

```c
#include <stdio.h>
#include <stdlib.h>

// CHAPTER 10

int main(void)
{
	// Use sizeof operator to print the size (in bytes) of the examples in the course

	// Use fgets to read 10 sentences and store them in an array statically allocated
	// Q: what size is it (in bytes)?

	// Use malloc to allocate 4000 chars
	// What do you get if you omit to include <stdlib.h>?

	// Use fgets to read 10 sentences and store them in an array dynamically allocated
	// Q: what size is it (in bytes)?

	// Allocate 2D array statically, fill it, and print it.
	// => See course

	// Check equivalence between array indices and pointers
	// => See course

	// Allocate 2D array dynamically, fill it, print it, then free it.
	// => see course

	return 0;
}
```
<!-- SNIPPET:END -->

## Exemples

### 10.01 : comment mémoriser des phrases sans réserver la taille maximale pour chacune ?
<!-- SNIPPET:BEGIN source_file=01_ReadSentencesStaticMemory.c id=1242.1_Exemples_10.01_DynamicAllocation_01_ReadSentencesStaticMemory.c run=true stdin="Bonjour Monsieur\nABC\nx\n byby\nHello\nThe quick brown fox\nC23\nmalloc\nfree\nBye" -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `01_ReadSentencesStaticMemory.c`**

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAXSIZE 500 // Maximum allowed characters

int main(void)
{
  char buffer[MAXSIZE + 1];
  char *text[10];
  int i;
  long size = 0;

  printf("Please enter 10 sentences:\n\n");
  for (i = 0; i < 10; i++)
  {
    printf("%d : ", i + 1);
    fgets(buffer, sizeof(buffer), stdin); // gets_s not always supported

    int nb_bytes = strlen(buffer);
    text[i] = malloc(nb_bytes + 1); // To hold \0 character

    // In case there is not enough memory, etc.
    if (text[i] == NULL)
    {
      printf("ERROR: not enough memory!\n");
      exit(EXIT_FAILURE);
    }

    strcpy(text[i], buffer); // copy sentence at the address returned by malloc
    size += nb_bytes;
  }

  printf("\nPrint the 10 sentences:\n\n");
  for (i = 0; i < 10; i++)
  {
    printf("%s", text[i]); // fgets keeps the '\n'
  }

  printf("\nTotal memory to store the sentences: %ld bytes instead of %d\n", size, 10 * MAXSIZE);

  for (i = 0; i < 10; i++)
  {
    free(text[i]);
    text[i] = NULL;
  }

  return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 01_ReadSentencesStaticMemory.exe 01_ReadSentencesStaticMemory.c
$ ./01_ReadSentencesStaticMemory.exe
Please enter 10 sentences:

1 : Bonjour Monsieur
2 : ABC
3 : x
4 :  byby
5 : Hello
6 : The quick brown fox
7 : C23
8 : malloc
9 : free
10 : Bye

Print the 10 sentences:

Bonjour Monsieur
ABC
x
 byby
Hello
The quick brown fox
C23
malloc
free
Bye

Total memory to store the sentences: 75 bytes instead of 5000
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
Chaque phrase est lue dans **`buffer`**, puis copiée dans un bloc alloué avec **`malloc`** à sa taille exacte (le **`'\n'`** gardé par **`fgets`** compris, plus le **`'\0'`**). Les blocs sont libérés avec **`free`** à la fin.
{{< /a_noter >}}

### 10.02 : que se passe-t-il quand on alloue de la mémoire sans jamais la libérer ?
<!-- SNIPPET:BEGIN source_file=02_Malloc.c id=1242.1_Exemples_10.01_DynamicAllocation_02_Malloc.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `02_Malloc.c`**

```c
#include <stdio.h>
#include <stdlib.h>

// Allocate memory in a loop
// WARNING: may crash your computer (or make it crawl)
int main(void)
{
	long total = 0;
	char *ptr = NULL;

	while (1)
	{
		ptr = malloc(1 * 1024 * 1024);

		if (ptr == NULL)
		{
			printf("\n\nNOT ENOUGH MEMORY!\n\n");
			return EXIT_FAILURE;
		}
		total += 1;
		printf("Allocate 1MB characters. Total memory = %ld MB\n", total);
	}

	return 0;
}
```
<!-- SNIPPET:END -->

{{< attention >}}
Ce programme alloue 1 Mo à chaque tour de boucle sans jamais appeler **`free`** : il consomme toute la mémoire disponible avant que **`malloc`** ne renvoie **`NULL`**, et peut ralentir fortement la machine. C'est pourquoi cet exemple n'est pas exécuté ici.
{{< /attention >}}

### 10.03 : comment un tableau à deux dimensions est-il rangé en mémoire ?
<!-- SNIPPET:BEGIN source_file=03_2DArray_NoPointer.c id=1242.1_Exemples_10.01_DynamicAllocation_03_2DArray_NoPointer.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `03_2DArray_NoPointer.c`**

```c
#include <stdio.h>

#define L 2
#define C 3
int main(void)
{
	int m[L][C] = { { 0, 1, 2},
	                {10,11,12} };

	printf(" 0  1  2\n10 11 12\n\n");

	for (int l = 0; l < L; l++)
	{
		for (int c = 0; c < C; c++)
		{
			printf("m[%d][%d] = %2d at address %p\n", l, c, m[l][c], (void *)&m[l][c]);
		}
	}

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 03_2DArray_NoPointer.exe 03_2DArray_NoPointer.c
$ ./03_2DArray_NoPointer.exe
 0  1  2
10 11 12

m[0][0] =  0 at address 0000007C201FFD60
m[0][1] =  1 at address 0000007C201FFD64
m[0][2] =  2 at address 0000007C201FFD68
m[1][0] = 10 at address 0000007C201FFD6C
m[1][1] = 11 at address 0000007C201FFD70
m[1][2] = 12 at address 0000007C201FFD74
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
Les adresses changent d'une exécution à l'autre ; seul leur écart compte : les 6 éléments se suivent, 4 octets par **`int`**, ligne après ligne.
{{< /a_noter >}}

### 10.04 : comment parcourir un tableau à deux dimensions avec un pointeur ?
<!-- SNIPPET:BEGIN source_file=04_2DArray.c id=1242.1_Exemples_10.01_DynamicAllocation_04_2DArray.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `04_2DArray.c`**

```c
#include <stdio.h>

#define L 2
#define C 3
int main(void)
{
	int m[L][C] = { { 0, 1, 2},
	                {10,11,12} };

	// m is of type int [2][3]: it is not an int **
	int *ptr = (int *)m;

	printf("m       = %p &m       = %p\n", (void *)m, (void *)&m);
	printf("m[0]    = %p &m[0]    = %p\n", (void *)m[0], (void *)&m[0]);
	printf("m[1]    = %p &m[1]    = %p\n", (void *)m[1], (void *)&m[1]);
	printf("m[0][0] = %d          &m[0][0] = %p\n\n", m[0][0], (void *)&m[0][0]);

	int l = 0;
	int c = 0;
	for (int i = 0; i < L * C; i++)
	{
		printf("&m[%d][%d] = %p (ptr+%d) = %p *(ptr+%d) = %2d\n", l, c, (void *)&m[l][c], i, (void *)(ptr + i), i, *(ptr + i));
		c++;
		if (c >= C)
		{
			c = 0;
			l++;
		}
	}

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 04_2DArray.exe 04_2DArray.c
$ ./04_2DArray.exe
m       = 000000893C7FFE50 &m       = 000000893C7FFE50
m[0]    = 000000893C7FFE50 &m[0]    = 000000893C7FFE50
m[1]    = 000000893C7FFE5C &m[1]    = 000000893C7FFE5C
m[0][0] = 0          &m[0][0] = 000000893C7FFE50

&m[0][0] = 000000893C7FFE50 (ptr+0) = 000000893C7FFE50 *(ptr+0) =  0
&m[0][1] = 000000893C7FFE54 (ptr+1) = 000000893C7FFE54 *(ptr+1) =  1
&m[0][2] = 000000893C7FFE58 (ptr+2) = 000000893C7FFE58 *(ptr+2) =  2
&m[1][0] = 000000893C7FFE5C (ptr+3) = 000000893C7FFE5C *(ptr+3) = 10
&m[1][1] = 000000893C7FFE60 (ptr+4) = 000000893C7FFE60 *(ptr+4) = 11
&m[1][2] = 000000893C7FFE64 (ptr+5) = 000000893C7FFE64 *(ptr+5) = 12
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

### 10.05 : quelles écritures désignent le même élément d'un tableau à deux dimensions ?
<!-- SNIPPET:BEGIN source_file=05_2DArray_Pointers_Equivalence.c id=1242.1_Exemples_10.01_DynamicAllocation_05_2DArray_Pointers_Equivalence.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `05_2DArray_Pointers_Equivalence.c`**

```c
#include <stdio.h>

#define ROWS 2
#define COLUMNS 3

int main(void)
{
	int m[ROWS][COLUMNS] =
		{
			{0, 1, 2},
			{10, 11, 12}};

	// m is of type int [2][3]: in an expression, it becomes an int (*)[3] (pointer to an array of 3 ints)
	printf("%d\n", m[1][2] + 3);
	printf("%d\n", (*(m + 1))[2] + 3);
	printf("%d\n", *(m[1] + 2) + 3);
	printf("%d\n", *(*(m + 1) + 2) + 3);

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 05_2DArray_Pointers_Equivalence.exe 05_2DArray_Pointers_Equivalence.c
$ ./05_2DArray_Pointers_Equivalence.exe
15
15
15
15
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

### 10.06 : comment allouer, utiliser et libérer une matrice dynamique ?
<!-- SNIPPET:BEGIN source_file=06_DynamicMatrix.c id=1242.1_Exemples_10.01_DynamicAllocation_06_DynamicMatrix.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `06_DynamicMatrix.c`**

```c
#include <stdio.h>
#include <stdlib.h>

#define ROWS 3
#define COLUMNS 5

int main(void)
{
	int **matrix;
	int i, j;

	// Reserve an array with 3 pointers (one for each row)
	matrix = malloc(sizeof(int *) * ROWS);
	if (matrix == NULL) exit(EXIT_FAILURE);

	// Reserve 5 columns per row
	for (i = 0; i < ROWS; i++)
	{
		matrix[i] = malloc(sizeof(int) * COLUMNS);
		if (matrix[i] == NULL) exit(EXIT_FAILURE);
	}

	// Initialize elements
	for (i = 0; i < ROWS; i++)
	{
		for (j = 0; j < COLUMNS; j++)
		{
			matrix[i][j] = (i + 1) + j;
		}
	}

	printf("%p\n", (void *)matrix);
	printf("%p\n", (void *)(matrix + 1));

	printf("%p\n", (void *)matrix[2]);
	printf("%p\n", (void *)(matrix[2] + 1));

	// Print matrix
	for (i = 0; i < ROWS; i++)
	{
		for (j = 0; j < COLUMNS; j++)
		{
			printf("%d\t", matrix[i][j]);
		}
		printf("\n");
	}

	// Free memory
	for (i = 0; i < ROWS; i++)
	{
		free(matrix[i]);
	}
	free(matrix);
	matrix = NULL;

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 06_DynamicMatrix.exe 06_DynamicMatrix.c
$ ./06_DynamicMatrix.exe
00000186129C2190
00000186129C2198
00000186129C2250
00000186129C2254
1	2	3	4	5	
2	3	4	5	6	
3	4	5	6	7
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
**`matrix + 1`** est 8 octets plus loin que **`matrix`** (un pointeur), **`matrix[2] + 1`** 4 octets plus loin que **`matrix[2]`** (un **`int`**). Les lignes allouées séparément ne sont pas forcément contiguës.
{{< /a_noter >}}

### 10.07 : comment dessiner une parabole avec un tableau de caractères ?
<!-- SNIPPET:BEGIN source_file=07_Parabole.c id=1242.1_Exemples_10.01_DynamicAllocation_07_Parabole.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `07_Parabole.c`**

```c
#include <stdio.h>

#define NMAX 21

void ComputeParabole(void);
void PrintParabole(void);

double par[NMAX];

int main(void)
{
	ComputeParabole();
	PrintParabole();

	return 0;
}

void ComputeParabole(void)
{
	int n;
	double x = -7;
	for (n = 0; n < NMAX; ++n)
	{
		par[n] = x * x;
		x += 0.7;
	}
}

void PrintParabole(void)
{
	int n;
	int Y;
	char title[] = "Parabole :";
	char space[80];
	for (n = 0; n < 80; ++n) space[n] = ' ';
	space[79] = 0;
	printf("%s\n", title);
	for (n = 0; n < NMAX; ++n)
	{
		Y = par[n];
		space[Y] = 'X';
		puts(space);
		space[Y] = ' ';
	}
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 07_Parabole.exe 07_Parabole.c
$ ./07_Parabole.exe
Parabole :
                                                 X                             
                                       X                                       
                               X                                               
                        X                                                      
                 X                                                             
            X                                                                  
       X                                                                       
    X                                                                          
 X                                                                             
X                                                                              
X                                                                              
X                                                                              
 X                                                                             
    X                                                                          
       X                                                                       
            X                                                                  
                 X                                                             
                        X                                                      
                               X                                               
                                       X                                       
                                                 X
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

### 10.08 : pourquoi faut-il de la place réservée pour lire une chaîne ?
<!-- SNIPPET:BEGIN source_file=08_UnallocatedString.c id=1242.1_Exemples_10.01_DynamicAllocation_08_UnallocatedString.c run=true stdin="Bonjour" -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `08_UnallocatedString.c`**

```c
#include <stdio.h>

int main(void)
{
	// WRONG: myString points to a string literal, which must not be modified.
	// char *myString = "Hello World";

	// OK: storage is allocated (100 chars)
	char myString[100] = "Hello World";

	printf("%s\n", myString);
	scanf("%99s", myString);
	printf("%s\n", myString);

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 08_UnallocatedString.exe 08_UnallocatedString.c
$ ./08_UnallocatedString.exe
Hello World
Bonjour
Bonjour
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< attention >}}
Avec **`char *myString = "Hello World";`**, **`myString`** pointe sur une chaîne littérale, qui ne doit pas être modifiée : **`scanf`** y écrirait quand même, ce qui est un comportement indéfini (UB). Le tableau **`char myString[100]`** réserve la place nécessaire.
{{< /attention >}}

## Exercices

### Exercice 1
Écrire un programme qui alloue dynamiquement des emplacements pour des tableaux d'entiers dont la taille est fournie par l'utilisateur.
Les allocations se poursuivront jusqu'à ce que l'on aboutisse à un débordement de mémoire.

{{< a_noter >}}
Voir la FAQ [Pourquoi le Task Manager de Windows ne montre pas la mémoire réellement utilisée par mon programme ?]({{< relref "/docs/cours/faq/#pourquoi-le-task-manager-de-windows-ne-montre-pas-la-m%c3%a9moire-r%c3%a9ellement-utilis%c3%a9e-par-mon-programme-" >}})
{{< /a_noter >}}

**Exemple :**

```terminal
Enter block size (in MB): 2000
Allocating block number 0, 0[MB]
Allocating block number 1, 2000[MB]
Allocating block number 2, 4000[MB]
Allocating block number 3, 6000[MB]
Allocating block number 4, 8000[MB]
Allocating block number 5, 10000[MB]
Allocating block number 6, 12000[MB]
Allocating block number 7, 14000[MB]
Allocating block number 8, 16000[MB]
Allocating block number 9, 18000[MB]
Allocating block number 10, 20000[MB]
Allocating block number 11, 22000[MB]
Allocating block number 12, 24000[MB]
Allocating block number 13, 26000[MB]
Allocating block number 14, 28000[MB]
Allocating block number 15, 30000[MB]
Allocating block number 16, 32000[MB]
Allocating block number 17, 34000[MB]
Allocating block number 18, 36000[MB]
Allocating block number 19, 38000[MB]
Allocating block number 20, 40000[MB]
Allocating block number 21, 42000[MB]
Allocating block number 22, 44000[MB]
Allocating block number 23, 46000[MB]
Allocating block number 24, 48000[MB]
Allocating block number 25, 50000[MB]
Allocating block number 26, 52000[MB]
Allocating block number 27, 54000[MB]
Allocating block number 28, 56000[MB]
Allocating block number 29, 58000[MB]
Allocating block number 30, 60000[MB]
Allocating block number 31, 62000[MB]
Allocating block number 32, 64000[MB]
Allocating block number 33, 66000[MB]
Allocating block number 34, 68000[MB]
Allocating block number 35, 70000[MB]
Allocating block number 36, 72000[MB]
Allocating block number 37, 74000[MB]
Allocating block number 38, 76000[MB]
Allocating block number 39, 78000[MB]
Allocating block number 40, 80000[MB]
Not enough memory
Total allocated memory: 80.00 [Gigabytes]
```

### Exercice 2
Écrire un programme qui alloue dynamiquement un tableau d'entiers.

1. La taille du tableau est saisie au clavier.
2. Le tableau est alloué dynamiquement.
3. Le tableau est rempli avec des valeurs aléatoires entre 32 et 126.
4. Parcourir le tableau et afficher les valeurs et les adresses du tableau, i) avec un formalime tableau; ii) avec un formalisme pointeur; iii) avec un pointeur incrémenté.
5. **[AVANCÉ]** idem que le point 4., mais en considérant que le tableau contient des caractères.
6. Libèrer la mémoire.

**Exemple (sans la partie avancée) :**
```terminal
Please enter a number: -1
Please enter a number: a
Please enter a number: 4
==========  Printing array as array
0000000000761470 => 108
0000000000761474 => 110
0000000000761478 => 43
000000000076147C => 38
==========  Printing array as pointer
0000000000761470 => 108
0000000000761474 => 110
0000000000761478 => 43
000000000076147C => 38
==========  Printing array as incremented pointer
0000000000761470 => 108
0000000000761474 => 110
0000000000761478 => 43
000000000076147C => 38
```

### Exercice 3 (transféré à la série 11)

### Exercice 4
Même exercice que le 2) mais avec un tableau à 2 dimensions.

**Exemple :**

```terminal
Please enter matrix dimensions (M N): a b
Please enter matrix dimensions (M N): -1 3
Please enter matrix dimensions (M N): 5 3
==========  Printing matrix as array
0000000000CC14C0 => 40
0000000000CC14C4 => 107
0000000000CC14C8 => 112
0000000000CC14E0 => 66
0000000000CC14E4 => 71
0000000000CC14E8 => 123
0000000000CC1500 => 95
0000000000CC1504 => 43
0000000000CC1508 => 54
0000000000CC1520 => 103
0000000000CC1524 => 55
0000000000CC1528 => 61
0000000000CC1540 => 36
0000000000CC1544 => 65
0000000000CC1548 => 53

40      107     112
66      71      123
95      43      54
103     55      61
36      65      53

==========  Printing matrix as pointer
0000000000CC14C0 => 40
0000000000CC14C4 => 107
0000000000CC14C8 => 112
0000000000CC14E0 => 66
0000000000CC14E4 => 71
0000000000CC14E8 => 123
0000000000CC1500 => 95
0000000000CC1504 => 43
0000000000CC1508 => 54
0000000000CC1520 => 103
0000000000CC1524 => 55
0000000000CC1528 => 61
0000000000CC1540 => 36
0000000000CC1544 => 65
0000000000CC1548 => 53

40      107     112
66      71      123
95      43      54
103     55      61
36      65      53

==========  Printing matrix as incremented pointer
0000000000CC14C0 => 40
0000000000CC14C4 => 107
0000000000CC14C8 => 112
0000000000CC14E0 => 66
0000000000CC14E4 => 71
0000000000CC14E8 => 123
0000000000CC1500 => 95
0000000000CC1504 => 43
0000000000CC1508 => 54
0000000000CC1520 => 103
0000000000CC1524 => 55
0000000000CC1528 => 61
0000000000CC1540 => 36
0000000000CC1544 => 65
0000000000CC1548 => 53

40      107     112
66      71      123
95      43      54
103     55      61
36      65      53
```

{{< notion_avancee>}}
### Exercice 5
Même exercice que le 2) mais avec un tableau à 3 dimensions.

{{< /notion_avancee>}}

{{< notion_avancee>}}
### Exercice 6
Écrire un programme qui lit 10 phrases d'une longueur maximale de 200 caractères au clavier et qui les mémorise dans un tableau de pointeurs sur `char` en réservant dynamiquement l'emplacement en mémoire pour les chaînes.
Ensuite, l'ordre des phrases est inversé en modifiant les pointeurs et le tableau résultant est affiché.
{{< /notion_avancee>}}