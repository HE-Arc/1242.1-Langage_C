---
title: "11. Pointeurs et fonctions II"
weight: 11
---

# CHAPITRE 11 : Pointeurs et fonctions II

## Slides
{{<slides "https://he-arc.github.io/1242.1-Langage_C-SLIDES/11_Fonctions_II.html">}}

[Version imprimable (faire CTRL+P)](https://he-arc.github.io/1242.1-Langage_C-SLIDES/11_Fonctions_II.html?print-pdf)

## Squelette à remplir
{{<a_faire>}}
Remplir le squelette suivant au fur et à mesure du cours.
{{</a_faire>}}
<!-- SNIPPET:BEGIN source_file=chap11.c id=1242.1_Skeletons_11_chap11.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `chap11.c`**

```c
#include <stdio.h>
#include <stdlib.h>
#include <stdarg.h>

// CHAPTER 11
int main(void)
{
	// 1)
	// Create a double variable and initialize it
	// Then create a pointer and initialize it to the address of the double variable
	// Finally, create a pointer to pointer and initialize it to the address of the pointer above.
	// Experiment

	// 2)
	// Create an array and use pointer to reference different element in this array (ptr + n, ptr++, etc.).

	// 3)
	// Same as in 2) but using subtraction

	// 4)
	// Change main input parameters to accept values from OS

	// 5)
	// Use a char * as an input in a function, then print it.

	// 6) Experiment with variadic functions in C
	// => What happens when using va_start without using the last named argument?

	// 7) Create a function that returns a pointer to a local variable
	// => what error do you get?

	// 8) WRONG Create a function that returns a pointer to a local string
	// => what error do you get?
	// => what should you do instead?

	// 9) Use pointers to functions for callbacks (see course)

	return 0;
}
```
<!-- SNIPPET:END -->

## Exemples

### 11.01 : comment un programme reçoit-il ses arguments et ses variables d'environnement ?
<!-- SNIPPET:BEGIN source_file=01_MainParameters.c id=1242.1_Exemples_11.01_FunctionsII_01_MainParameters.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `01_MainParameters.c`**

```c
// Author: FRT
// Date: 01.02.06

#include <stdio.h>

int main(int argc, char *argv[], char *env[])
{
	int i;
	int return_value;

	printf("Argc = %d\n\n", argc);

	printf("\nCommand line %d parameters are:\n\n", argc);
	for (i = 0; i < argc; i++)
	{
		printf("  argv[%d] : %s\n", i, argv[i]);
	}

	printf("\nCommand line %d parameters are:\n\n", argc);
	i = 0;
	while (argv[i] != NULL)
	{
		printf("  argv[%d] : %s\n", i, argv[i]);
		i++;
	}

	printf("\nEnvironment variables are:\n\n");
	i = 0;
	while (env[i] != NULL)
	{
		printf("   env[%d] : %s\n", i, env[i]);
		i++;
	}

	if (argc > 3)
	{
		sscanf(argv[2], "%d", &return_value); // convert from string to integer
	}
	else
	{
		return_value = 0;
	}
	printf("--> returned value %d\n", return_value);

	return return_value;
}
```
<!-- SNIPPET:END -->

{{< a_noter >}}
Cet exemple n'est pas exécuté ici : il affiche toutes les variables d'environnement de la machine. Lancé avec **`.\01_MainParameters.exe p1 0 p2 2`**, il affiche **`argc`** (5), puis **`argv[0]`** à **`argv[4]`**, et renvoie au système la valeur de **`argv[2]`** (ici **`0`**). Le 3<sup>e</sup> paramètre **`char *env[]`** de **`main`** n'est pas prévu par la norme C : gcc et MSVC l'acceptent, **`getenv()`** est la manière portable de lire une variable d'environnement.
{{< /a_noter >}}

### 11.04 : comment appeler une fonction à travers un pointeur de fonction ?
<!-- SNIPPET:BEGIN source_file=04_SimpleFunctionPointer.c id=1242.1_Exemples_11.01_FunctionsII_04_SimpleFunctionPointer.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `04_SimpleFunctionPointer.c`**

```c
#include <stdio.h>

void f1(void);
void f2(void);
void f3(void);
void f4(int);

int main(void)
{
	void (*ptr_fct_void)(void);
	void (*ptr_fct_int)(int);

	ptr_fct_void = f1;
	(*ptr_fct_void)();

	ptr_fct_void = f2;
	(*ptr_fct_void)();

	ptr_fct_void = f3;
	ptr_fct_void();

	ptr_fct_int = f4;
	(*ptr_fct_int)(3);
	(*ptr_fct_int)(2);

	return 0;
}

void f1(void)
{
	printf("Executing %s \n", __func__);
}

void f2(void)
{
	printf("Executing %s \n", __func__);
}

void f3(void)
{
	printf("Executing %s \n", __func__);
}

void f4(int j)
{
	printf("Executing %s(%d) \n", __func__, j);
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 04_SimpleFunctionPointer.exe 04_SimpleFunctionPointer.c
$ ./04_SimpleFunctionPointer.exe
Executing f1 
Executing f2 
Executing f3 
Executing f4(3) 
Executing f4(2)
```
<p class="run-info">Compiled and executed on 2026-12-07 09:14 from ff11fd2.</p>
<!-- SNIPPET:END -->

### 11.05 : comment utiliser un tableau de pointeurs de fonctions ?
<!-- SNIPPET:BEGIN source_file=05_ArrayFunctionPointer.c id=1242.1_Exemples_11.01_FunctionsII_05_ArrayFunctionPointer.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `05_ArrayFunctionPointer.c`**

```c
#include <stdio.h>
#include <stdlib.h>

void  f1(void);
void  f2(void);
void  f3(void);
void  f4(void);

// typedef void (*fptrTy)();

int main(void)
{
	// fptrTy ftab[4]; // Declaration of an array of pointers
	void (*ftab[4])();

	ftab[0] = f1;
	ftab[1] = f3;
	ftab[2] = f2;
	ftab[3] = f4;

	int i;
	for (i = 0; i < 4; i++)
	{
		(*ftab[i])();
	}

	//ftab[3]();
	//*ftab[3]()

	return 0;
}


void f1(void)
{
	printf("Executing %s \n", __func__);
}

void f2(void)
{
	printf("Executing %s \n", __func__);
}

void f3(void)
{
	printf("Executing %s \n", __func__);
}

void f4(void)
{
	printf("Executing %s \n", __func__);
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 05_ArrayFunctionPointer.exe 05_ArrayFunctionPointer.c
$ ./05_ArrayFunctionPointer.exe
Executing f1 
Executing f3 
Executing f2 
Executing f4
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

### 11.06 : peut-on soustraire deux pointeurs sur `void` ou deux pointeurs de fonctions ?
<!-- SNIPPET:BEGIN source_file=06_VoidPointerArithmetic.c id=1242.1_Exemples_11.01_FunctionsII_06_VoidPointerArithmetic.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `06_VoidPointerArithmetic.c`**

```c
#include <stdio.h>

int f1(void)
{
  return 99;
}

int f2(void)
{
  return 199;
}

int main(void)
{
  int tab[4] = {1, 2, 3, 4};
  void *p1 = tab + 1;
  void *p2 = tab + 3;

  // error: pointer of type 'void *' used in subtraction
  // int i = p2 - p1;
  // OK once converted back to the pointed type
  printf("(int *)p2 - (int *)p1 = %td\n", (int *)p2 - (int *)p1);

  int (*f1_ptr)(void) = f1;
  int (*f2_ptr)(void) = f2;

  // error: pointer to a function used in subtraction
  // int j = f2 - f1;
  // OK: calling the functions through their pointers
  printf("f1_ptr() = %d, f2_ptr() = %d\n", f1_ptr(), f2_ptr());

  return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 06_VoidPointerArithmetic.exe 06_VoidPointerArithmetic.c
$ ./06_VoidPointerArithmetic.exe
(int *)p2 - (int *)p1 = 2
f1_ptr() = 99, f2_ptr() = 199
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
gcc refuse les deux soustractions en commentaire : l'arithmétique des pointeurs compte en éléments, elle n'a pas de sens pour **`void *`** (pas de taille d'élément) ni pour un pointeur de fonction. Converti en **`int *`**, **`p2 - p1`** donne bien 2 éléments.
{{< /a_noter >}}

### 11.07 : comment écrire une fonction qui reçoit un nombre variable d'arguments ?
<!-- SNIPPET:BEGIN source_file=07_variadic_function.c id=1242.1_Exemples_11.01_FunctionsII_07_variadic_function.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `07_variadic_function.c`**

```c
#include <stdarg.h>
#include <stdio.h>

int find_max(int n, int x1, ...)
{
  va_list list;

  int current_value = x1;
  int current_max = x1;

  printf("%d ", x1);

  va_start(list, x1);

  for (int i = 1; i < n; ++i)
  {
    current_value = va_arg(list, int);

    printf("%d ", current_value);

    if (current_value > current_max)
    {
      current_max = current_value;
    }
  }

  va_end(list);
  return current_max;
}

int main(void)
{
  int max = find_max(5, 5, 4, 3, 2, 1);
  printf("\nmax = %d\n", max);

  return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 07_variadic_function.exe 07_variadic_function.c
$ ./07_variadic_function.exe
5 4 3 2 1 
max = 5
```
<p class="run-info">Compiled and executed on 2026-12-07 10:43 from ff11fd2.</p>
<!-- SNIPPET:END -->

### 11.97 : que se passe-t-il quand une fonction retourne l'adresse d'une variable locale ?
<!-- SNIPPET:BEGIN source_file=97_ReturnAddressLocalVariable.c id=1242.1_Exemples_11.01_FunctionsII_97_ReturnAddressLocalVariable.c run=true cflags="-Wno-error=return-local-addr" -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `97_ReturnAddressLocalVariable.c`**

```c
#include <stdio.h>
char *return_address_of_local_variable(void);

int main(void)
{
  char *s = return_address_of_local_variable();
  printf("String returned: %s\n", s);

  return 0;
}

char *return_address_of_local_variable(void)
{
  char local_variable[] = "Hello";

  return local_variable;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -Wno-error=return-local-addr -o 97_ReturnAddressLocalVariable.exe 97_ReturnAddressLocalVariable.c
97_ReturnAddressLocalVariable.c: In function 'return_address_of_local_variable':
97_ReturnAddressLocalVariable.c:16:10: warning: function returns address of local variable [-Wreturn-local-addr]
   16 |   return local_variable;
      |          ^~~~~~~~~~~~~~
$ ./97_ReturnAddressLocalVariable.exe
String returned: (null)
```
<p class="run-info">Compiled and executed on 2026-12-07 10:38 from ff11fd2.</p>
<!-- SNIPPET:END -->

{{< attention >}}
La variable locale **`local_variable`** disparaît à la fin de la fonction : l'adresse retournée ne désigne plus rien, l'utiliser est un comportement indéfini (UB). gcc le signale (**`-Wreturn-local-addr`**) et renvoie **`NULL`** à la place de cette adresse. **`printf("%s", NULL)`** est lui aussi un UB : sous MinGW, il affiche **`(null)`**, ailleurs le programme peut planter. Pour retourner une chaîne, utiliser une variable **`static`**, un tableau alloué avec **`malloc`** (à libérer par l'appelant) ou un tableau fourni par l'appelant en paramètre.
{{< /attention >}}

### 11.98 : comment passer un tableau 2D à une fonction ?
<!-- SNIPPET:BEGIN source_file=98_2DArrays.c id=1242.1_Exemples_11.01_FunctionsII_98_2DArrays.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `98_2DArrays.c`**

```c
#include <stdio.h>
#include <stdlib.h>

// gcc error: variable-sized object may not be initialized
// const int N = 9;
// const int M = 10;
#define N 2
#define M 2

// PROS:
//
// CONS:
//   - Not generic: will only work with "hardcoded" first AND second dimensions
void init_static_2d_array_V1(int array[N][M], int nb_rows, int nb_cols);
void print_static_2d_array_V1(int array[N][M], int nb_rows, int nb_cols);

// PROS:
//
// CONS:
//   - Not generic: will only work with "hardcoded" second dimension (* x M arrays).
void init_static_2d_array_V2(int array[][M], int nb_rows, int nb_cols);
void print_static_2d_array_V2(int array[][M], int nb_rows, int nb_cols);

// PROS:
//  - Generic: will work with any 2D array
// CONS:
//  - Cast is needed
//  - Pointer arithmetic needed
//  - OR we must handle the first dimension ourselves
void init_static_2d_array_V3(int *array, int nb_rows, int nb_cols);
void print_static_2d_array_V3(int *array, int nb_rows, int nb_cols);

// PROS:
//  - Generic: will work with any 2D array
//  - Use array formalism (somehow)
// CONS:
//  - Cast ARE needed
//  - Complex casts are needed
//  - Pointers still there
void init_static_2d_array_V4(int *array, int nb_rows, int nb_cols);
void print_static_2d_array_V4(int *array, int nb_rows, int nb_cols);

// PROS:
//  - Generic: will work with any 2D array
//  - Easy: use array formalism
// CONS:
//  - C99 or later
//  - Sized must be passed before the array
void init_vla_2d_array(int nb_rows, int nb_cols, int array[nb_rows][nb_cols]);
void print_vla_2d_array(int nb_rows, int nb_cols, int array[nb_rows][nb_cols]);

int **create_dynamic_2d_array(int nb_rows, int nb_cols);
void destroy_dynamic_2d_array(int **array, int nb_rows); // cols not needed here
void init_dynamic_2d_array(int **dynamic_array, int nb_rows, int nb_cols);
void print_dynamic_2d_array(int **dynamic_array, int nb_rows, int nb_cols);

const int VLA_N = 3;
const int VLA_M = 3;

int main(void)
{
  // Dimensions are known at compile time
  // => Static array
  // => Can be initialized
  int static_2d_array[N][M] = {0};
  init_static_2d_array_V1(static_2d_array, N, M);
  print_static_2d_array_V1(static_2d_array, N, M);

  init_static_2d_array_V2(static_2d_array, N, M);
  print_static_2d_array_V2(static_2d_array, N, M);

  // Cast is needed to cast from int (*)[M] to int *
  init_static_2d_array_V3((int*)static_2d_array, N, M);
  print_static_2d_array_V3((int*)static_2d_array, N, M);

  // Cast is needed to cast from int (*)[M] to int *
  init_static_2d_array_V4((int*)static_2d_array, N, M);
  print_static_2d_array_V4((int*)static_2d_array, N, M);

  // gcc error: variable-sized object may not be initialized
  // Dimensions are known at runtime
  // => Variable Length Array (VLA)
  // => Cannot be initialized
  // int vla_2d_array[VLA_N][VLA_M] = {0};

  int vla_2d_array[VLA_N][VLA_M];

  init_vla_2d_array(VLA_N, VLA_M, vla_2d_array);
  print_vla_2d_array(VLA_N, VLA_M, vla_2d_array);

  // Static arrays can be interpreted as VLA if needed
  init_vla_2d_array(N, M, static_2d_array);
  print_vla_2d_array(N, M, static_2d_array);

  int **dynamic_array = create_dynamic_2d_array(9, 5);
  init_dynamic_2d_array(dynamic_array, 9, 5);
  print_dynamic_2d_array(dynamic_array, 9, 5);
  destroy_dynamic_2d_array(dynamic_array, 9);

  return 0;
}

void init_static_2d_array_V1(int array[N][M], int nb_rows, int nb_cols)
{
  for (int i = 0; i < nb_rows; ++i)
  {
    for (int j = 0; j < nb_cols; ++j)
    {
      array[i][j] = 10*i + j;
    }
  }
}

void print_static_2d_array_V1(int array[N][M], int nb_rows, int nb_cols)
{
  for (int i = 0; i < nb_rows; ++i)
  {
    for (int j = 0; j < nb_cols; ++j)
    {
      printf("%d\t", array[i][j]);
    }
    printf("\n");
  }
  printf("\n");
}

void init_static_2d_array_V2(int array[][M], int nb_rows, int nb_cols)
{
  for (int i = 0; i < nb_rows; ++i)
  {
    for (int j = 0; j < nb_cols; ++j)
    {
      array[i][j] = 10*i + j;
    }
  }
}

void print_static_2d_array_V2(int array[][M], int nb_rows, int nb_cols)
{
  for (int i = 0; i < nb_rows; ++i)
  {
    for (int j = 0; j < nb_cols; ++j)
    {
      printf("%d\t", array[i][j]);
    }
    printf("\n");
  }
  printf("\n");
}

void init_static_2d_array_V3(int *array, int nb_rows, int nb_cols)
{
  for (int i = 0; i < nb_rows; ++i)
  {
    for (int j = 0; j < nb_cols; ++j)
    {
      *(array + i*nb_cols + j) = 10*i + j;
    }
  }
}

void print_static_2d_array_V3(int *array, int nb_rows, int nb_cols)
{
  for (int i = 0; i < nb_rows; ++i)
  {
    for (int j = 0; j < nb_cols; ++j)
    {
      // printf("%d\t", *(array + i*nb_cols + j));
      // **OR**
      printf("%d\t", array[i*nb_cols + j]);
    }
    printf("\n");
  }
  printf("\n");
}

void init_static_2d_array_V4(int *array, int nb_rows, int nb_cols)
{
  int(*p_array)[nb_rows][nb_cols] = (int(*)[nb_rows][nb_cols])array;

  for (int i = 0; i < nb_rows; ++i)
  {
    for (int j = 0; j < nb_cols; ++j)
    {
      (*p_array)[i][j] = 10*i + j;
    }
  }
}

void print_static_2d_array_V4(int *array, int nb_rows, int nb_cols)
{
  int(*p_array)[nb_rows][nb_cols] = (int(*)[nb_rows][nb_cols])array;

  for (int i = 0; i < nb_rows; ++i)
  {
    for (int j = 0; j < nb_cols; ++j)
    {
      printf("%d\t", (*p_array)[i][j]);
    }
    printf("\n");
  }
  printf("\n");
}

void init_vla_2d_array(int nb_rows, int nb_cols, int array[nb_rows][nb_cols])
{
  for (int i = 0; i < nb_rows; ++i)
  {
    for (int j = 0; j < nb_cols; ++j)
    {
      array[i][j] = 10*i + j;
    }
  }
}

void print_vla_2d_array(int nb_rows, int nb_cols, int array[nb_rows][nb_cols])
{
  for (int i = 0; i < nb_rows; ++i)
  {
    for (int j = 0; j < nb_cols; ++j)
    {
      printf("%d\t", array[i][j]);
    }
    printf("\n");
  }
  printf("\n");
}

int **create_dynamic_2d_array(int nb_rows, int nb_cols)
{
  int **array = malloc(nb_rows*sizeof(int*));
  for (int i = 0; i < nb_rows; ++i)
  {
    array[i] = malloc(nb_cols*sizeof(int));
  }

  return array;
}

void destroy_dynamic_2d_array(int **array, int nb_rows)
{
  for (int i = 0; i < nb_rows; ++i)
  {
    free(array[i]);
  }

  free(array);
  array = NULL;
}

void init_dynamic_2d_array(int **array, int nb_rows, int nb_cols)
{
  for (int i = 0; i < nb_rows; ++i)
  {
    for (int j = 0; j < nb_cols; ++j)
    {
      // Warning
      // *(array +i*nb_cols + j) = 10*i + j; WONT work because array is a pointer to a pointer
      array[i][j] = 10*i + j;
    }
  }
}

void print_dynamic_2d_array(int **array, int nb_rows, int nb_cols)
{
  for (int i = 0; i < nb_rows; ++i)
  {
    for (int j = 0; j < nb_cols; ++j)
    {
      printf("%d\t", array[i][j]);
    }
    printf("\n");
  }
  printf("\n");
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 98_2DArrays.exe 98_2DArrays.c
$ ./98_2DArrays.exe
0	1	
10	11	

0	1	
10	11	

0	1	
10	11	

0	1	
10	11	

0	1	2	
10	11	12	
20	21	22	

0	1	
10	11	

0	1	2	3	4	
10	11	12	13	14	
20	21	22	23	24	
30	31	32	33	34	
40	41	42	43	44	
50	51	52	53	54	
60	61	62	63	64	
70	71	72	73	74	
80	81	82	83	84
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

| Version | Avantages | Inconvénients |
| --- | --- | --- |
| **`V1`** : 1ère et 2nde dimensions fixes et connues à la compilation (**`int array[N][M]`**) | Fonctionne avec les anciennes versions de C. | Solution non-générique. Elle ne fonctionne que pour des tableaux 2D de taille N x M. |
| **`V2`** : 2nde dimension fixe et connue à la compilation (**`int array[][M]`**) | Fonctionne avec les anciennes versions de C. | Solution non-générique. Elle ne fonctionne que pour des tableaux 2D de taille * x M. |
| **`V3`** : utilisation de pointeurs (**`int *array`**) | Fonctionne avec les anciennes versions de C. Solution générique. | Solution plus complexe car on utilise des pointeurs. Il faut caster le tableau au moment de l'appel aux fonctions. |
| **`V4`** 🌶️ : utilisation de pointeurs avec formalisme tableau | Solution générique. On peut utiliser le formalisme tableau. | Solution encore plus complexe car il faut faire des casts. Il faut caster le tableau au moment de l'appel aux fonctions. |
| **`vla`** : tableaux 2D de taille variable (VLA) | Solution générique. Solution intuitive et simple. | C99 ou ultérieure uniquement. Il faut passer les dimensions du tableau avant le tableau. |
| **`dynamic`** : tableaux 2D dynamiques (**`int **array`**) | Fonctionne avec les anciennes versions de C. Solution générique. Meilleure gestion de la mémoire que les tableaux statiques. | Solution plus compliquée car elle utilise l'allocation dynamique de mémoire ainsi que les pointeurs. |

{{< a_noter >}}
**`V4`** et **`vla`** utilisent des types de taille variable (VLA) : MSVC ne les accepte pas. Les tableaux dynamiques (**`malloc`**, **`free`**) sont présentés au chapitre 10.
{{< /a_noter >}}

### 🌶️ 11.99 : pourquoi `f1`, `&f1` et `*f1` donnent-ils le même pointeur de fonction ?
<!-- SNIPPET:BEGIN source_file=99_ImplicitConversionIntoFunctionPointer.c id=1242.1_Exemples_11.01_FunctionsII_99_ImplicitConversionIntoFunctionPointer.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `99_ImplicitConversionIntoFunctionPointer.c`**

```c
#include <stdio.h>

void f1(int);

int main(void)
{
  void (*ptr_f1)(int) = NULL;

  // SEE Norm, 6.3.2.1.4:
  // "A function designator is an expression that has function type.
  // Except when it is the operand of the sizeof operator or the unary & operator,
  // a function designator with type function returning type is converted to
  // an expression that has type pointer to function returning type."
  //

  // pointer to function
  ptr_f1 = &f1;
  (*ptr_f1)(-1);

  // implicit conversion to pointer to function
  ptr_f1 = f1;
  (*ptr_f1)(0);

  // f1 is first converted to pointer to function,
  // then * is applied,
  // then the result is converted to pointer to function
  ptr_f1 = *f1;
  (*ptr_f1)(1);

  // etc.
  ptr_f1 = **f1;
  (*ptr_f1)(2);

  // etc...
  ptr_f1 = ***f1;
  (*ptr_f1)(3);

  // NOTE: this does not work however:
  // the conversion is only done from function, to pointer to function.
  // And not the other way around.

  // ptr_f1 = &&f1;
  // (*ptr_f1)(-2);

  // Any combination is possible (though useless)
  ptr_f1 = *&*&*&*&*&*&*f1;
  (*ptr_f1)(-2);
  ptr_f1 = *&*&*&*&*&*&f1;
  (*ptr_f1)(-3);
  ptr_f1 = ****************************************f1;
  (*ptr_f1)(40);

  return 0;
}

void f1(int i)
{
  printf("Executing %s(%d)\n", __func__, i);
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 99_ImplicitConversionIntoFunctionPointer.exe 99_ImplicitConversionIntoFunctionPointer.c
$ ./99_ImplicitConversionIntoFunctionPointer.exe
Executing f1(-1)
Executing f1(0)
Executing f1(1)
Executing f1(2)
Executing f1(3)
Executing f1(-2)
Executing f1(-3)
Executing f1(40)
```
<p class="run-info">Compiled and executed on 2026-12-07 10:38 from ff11fd2.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
Sauf derrière **`sizeof`** ou **`&`**, le nom d'une fonction est converti automatiquement en pointeur sur cette fonction. **`*f1`** déréférence ce pointeur, ce qui redonne la fonction, aussitôt reconvertie en pointeur : on peut empiler les **`*`** autant qu'on veut. **`&&f1`** ne compile pas : **`&f1`** est une valeur calculée, pas une variable rangée en mémoire : on ne peut pas prendre son adresse.
{{< /a_noter >}}

## Exercices

### Exercice 1 [DÉPLACÉE]
VOIR Chapitre 9, exercice 10.

### Exercice 2
Écrire une fonction **`ch11_ex02_Reset()`** qui remet à zéro une valeur entière passée en argument.
Écrire une fonction **`ch11_ex02_TestAndReset`** qui appelle la fonction **`ch11_ex02_Reset()`** si la valeur reçue (sous forme de pointeur) est différente de 0.

### Exercice 3
Écrire une fonction void **`ch11_ex03_ResetPointer()`** qui met à **`NULL`** un pointeur d'entier passé en paramètre.

### Exercice 4
Reprendre l’exercice 2 de la série 10, et « factoriser » le programme écrit en encapsulant le code dans les fonctions **`read_size()`**, **`allocate_array()`**, **`fill_array()`**, **`print_array()`**, **`free_array()`**.
Le programme principal (main) prendra alors une forme concise et modulaire :

```c
int main(void)
{
	int *ptr_tab = NULL;
	int N;
	N = read_size();
	ptr_tab = allocate_array(N);
	fill_array(ptr_tab, N);
	print_array(ptr_tab, N);
	printf("%p %d bytes\n", ptr_tab, (int)sizeof(ptr_tab));
	free_array(&ptr_tab);
	printf("%p %d bytes\n", ptr_tab, (int)sizeof(ptr_tab));
	// Note: the variable ptr_tab still exists here (4 bytes)

	return 0;
}
```

### Exercice 5
a) Écrire un programme qui accepte un argument de type char à son lancement.
Celui-ci déterminera la langue de l’utilisateur et affichera un message de salutations approprié.

b) Si la langue n’est pas supportée définir un code d’erreur et le renvoyer au système d’exploitation.
Afficher un message informatif.
 
**Exemples :**
```terminal
> .\Saluations.exe
Hello world!

> .\Saluations.exe e
Hello World!

> .\Saluations.exe F
Salut tout le monde!

> .\Saluations.exe d
Salu Tzame!

> .\Saluations.exe I
Ciao Mondo!

> .\Saluations.exe z
Langue non supportee, Achetez la version PREMIUM!
```

### Exercice 6
Écrire une fonction **`compute_integral()`** qui calcule l’intégrale I d’une fonction **`f(x)`** quelconque définie entre deux bornes x=a et x=b :

{{<katex>}} I = \int_{a}^{b} f(x)dx {{</katex>}}

La fonction **`compute_integral()`** prendra en paramètre un pointeur sur la fonction dont on veut calculer l’intégrale (callback), et les valeurs réelles de a et b. 

Le calcul de l’intégrale se fera selon une méthode simple d’accumulation de toutes les valeurs de la fonction de calcul entre les limites a et b.
On subdivisera en 1000 tranches la fonction et cumuler les surfaces rectangulaires selon le principe suivant :

{{< figure src="/images/ch11_ex06_integral.png#center" >}}

### Exercice 7
Écrire une fonction **`ch11_ex07_EditArray()`** qui reçoit en paramètre un tableau d'entiers, sa taille ainsi qu’une fonction qui va modifier les éléments du tableau. 
Deux fonctions seront utilisées, **`ch11_ex07_Times2()`** et **`ch11_ex07_Times4()`** (voir plus bas).
Ces fonctions seront appliquées à tous les éléments du tableau.
Elles sont passées en arguments à la fonction **`ch11_ex07_EditArray()`** de 3 manières différentes :
1. La fonction elle-même
2. Un pointeur de fonction
3. Un élément d’un tableau de pointeurs de fonction.

Enfin, écrire une fonction **`ch11_ex07_FunctionsPointers()`** permettant de tester les 3 manières de passer une fonction en paramètre.

La fonction **`ch11_ex07_Times2()`** prend un entier en paramètre, le multiplie par 2, puis retourne le résultat.

La fonction **`ch11_ex07_Times4()`** prend un entier en paramètre, le multiplie par 4, puis retourne le résultat.

**Exemples :**
```terminal
                          Initial array:     1     2     3     4
                            Function x2:     2     4     6     8
                            Function x4:     8    16    24    32 
                    Function pointer x2:    16    32    48    64
                    Function pointer x4:    64   128   192   256
                Function pointers array:   128   256   384   512
                Function pointers array:   512  1024  1536  2048
```

**Squelette de la fonction `ch11_ex07_FunctionsPointers()` :**
```c
void ch11_ex07_FunctionsPointers(void)
{  
  int tab[] = {1, 2, 3, 4};
  int size = sizeof(tab) / sizeof(int);
  ch11_ex07_PrintArray("Initial array:", tab, size);

  // TODO: call ch11_ex07_EditArray() with functions directly
  ch11_ex07_PrintArray("Function x2:", tab, size);

  // TODO: call ch11_ex07_EditArray() with functions directly
  ch11_ex07_PrintArray("Function x4:", tab, size);

  // TODO: define a function pointer to ch11_ex07_Times2

  // TODO: call ch11_ex07_EditArray() with a function pointer
  ch11_ex07_PrintArray("Function pointer x2:", tab, size);

  // TODO: define a function pointer to ch11_ex07_Times4

  // TODO: call ch11_ex07_EditArray() with a function pointer
  ch11_ex07_PrintArray("Function pointer x4:", tab, size);

  // TODO: define an array containing 2 functions pointers

  for (int i = 0; i < 2; i++)
  {
    // TODO: call ch11_ex07_EditArray with elements of the defined functions pointers array
    ch11_ex07_PrintArray("Function pointers array:", tab, size);
  }
}
```

**Fonction `ch11_ex07_PrintArray()` :**

```c
void ch11_ex07_PrintArray(const char *text, int t[], int n)
{
  printf("%40s ", text);
  for (int i = 0; i < n; i++)
  {
    printf("%5d ", t[i]);
  }
  printf("\n");
}
```

### Exercice 8
Compléter l’exercice 3 de manière à pouvoir trier le tableau une fois dans l’ordre croissant et une fois dans l’ordre décroissant avec la fonction `qsort()` de la bibliothèque `<stdlib.h>`.

#### Description de la fonction `qsort()`
##### Introduction
La fonction **`qsort()`** implémente un algorithme de tri non spécifié qui permet de trier tout ou partie de n'importe quel tableau de données, du moment qu'il existe un critère de tri dans les données.
Elle s'appuie sur une fonction utilisateur qui se charge d'exprimer le critère de tri.

##### Interface
Le prototype de la fonction **`qsort()`** est : 
```c
void qsort(void *tableau, size_t nb_elem, size_t taille_elem, int (*compare) (void const *a, void const *b));
```

**Paramètres :**
- **`void *tableau` :** adresse du 1er élément du tableau (pas constant) à trier
- **`size_t nb_elem` :** nombre d'éléments du tableau à trier. Ne pas confondre avec sa taille.
- **`size_t taille_elem` :** taille d'un élément du tableau (**`sizeof (*tab)`**)
- **`int (*compare) (void const *a, void const *b)` :** adresse de la fonction de comparaison (pointeur de fonction) à fournir.
Cette fonction possède 2 paramètres **`void const *a`** et **`void const *b`** représentant l'adresse d'un des éléments du tableau en cours d'évaluation par l'algorithme.

La fonction **`compare()`** doit retourner un **`int`** avec la valeur suivante (tri croissant) :
- = 0 si le critère de `a` est égal au critère de `b`
- < 0 si le critère de `a` est inférieur au critère de `b`
- &gt; 0 si le critère de `a` est supérieur au critère de `b`

##### Comportement
La fonction **`qsort()`** effectue le tri du tableau selon le critère indiqué.
La valeur retournée par la fonction de comparaison permet à l'algorithme de prendre les décisions qui s'imposent.
La fonction de comparaison reçoit l'adresse des 2 éléments en cours d'évaluation.
Par l'intermédiaire de pointeurs locaux typés et initialisés avec ces paramètres, elle doit évaluer le critère de tri et retourner un `int` de la valeur résultant de l'évaluation.
Pour un entier, une simple différence suffit.
Pour une chaine, les fonctions **`strcmp()`**, **`strncmp()`** ont été conçues pour ça.
Pour un réel, c'est plus délicat, car la notion d'égalité est soumise à l'appréciation d'un EPSILON qui dépend de la précision recherchée.

<!-- ARGOS:BEGIN -->
<!-- GENERATED by tools/argos_sections.py — DO NOT EDIT. -->

## ARGOS

Exercices d'auto-évaluation **[ARGOS]({{< relref "/docs/cours/ARGOS" >}})** à faire après ce chapitre (🟢 facile, 🟡 moyen, 🔴 difficile) :

- 🟢 [0142 — Matrix Add](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0142_MatrixAdd/README.fr.md)
- 🟢 [0295 — Sum Of](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0295_SumOf/README.fr.md)
- 🟡 [0035 — Reset Pointer](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0035_ResetPointer/README.fr.md)
- 🟡 [0294 — Matrix Sum Vla](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0294_MatrixSumVla/README.fr.md)
- 🟡 [0215 — Apply Callback](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0215_ApplyCallback/README.fr.md)
- 🟡 [0217 — Map Function](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0217_MapFunction/README.fr.md)
- 🟡 [0219 — Sort By Criterion](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0219_SortByCriterion/README.fr.md)
- 🔴 [0036 — Functions Pointers](https://github.com/HE-Arc/ARGOS/blob/main/.argos/exercises/ex_0036_FunctionsPointers/README.fr.md)

<!-- ARGOS:END -->
