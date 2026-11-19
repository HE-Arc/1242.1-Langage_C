---
title: "12. Structures II"
weight: 11
---

# CHAPITRE 12 : Structures et types composés

## Slides
{{<slides "https://he-arc.github.io/1242.1-Langage_C-SLIDES/12_StructuresEtType.html">}}

[Version imprimable (faire CTRL+P)](https://he-arc.github.io/1242.1-Langage_C-SLIDES/12_StructuresEtType.html?print-pdf)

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
#include <stdarg.h>

// CHAPTER 12
int main(void)
{
	// 1) Declare a structure using typedef

  // 2) Allocate a pointer to such a structure.
  // Access to its members (using -> operator and (*the_struct).the_member)

  // 3) Assign a structure to another one.
  // Check that we can actually assign structures containing strings, while we cannot copy strings directly.

  // 4) Experiment with structures and pointers to structures passed as parameters to functions, and returned from a function.

  // 5) Bitfields: not much to experiment with

  // 6) Unions: not much to experiment with

  // 7) Create and experiment with enums

  // 8) Experiment with typedef for enums and functions pointers
	
	return 0;
}
```
<!-- SNIPPET:END -->

## Exemples

### 12.01 : comment copier une structure qui contient une chaîne ?
<!-- SNIPPET:BEGIN source_file=01_Structure.c id=1242.1_Exemples_12_StructuresEtTypes_01_Structure.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `01_Structure.c`**

```c
#include <stdio.h>
#include <string.h>

struct patient_file
{
	char name[25];
	int age;
	float height, weight;
};

int main(void)
{
	struct patient_file patient_a = { "Dupont", 25, 180.0f, 85.0f };
	struct patient_file patient_b;

	printf("patient_a.name: %s\n", patient_a.name);

	patient_b = patient_a;
	printf("patient_b.name: %s\n", patient_b.name);

	strcpy(patient_a.name, "Toto");
	printf("patient_a.name: %s\n", patient_a.name);
	printf("patient_b.name: %s\n", patient_b.name);

	// ERROR: arrays cannot be assigned, we should use strcpy here
	// patient_a.name = patient_b.name;
	patient_a.age = 2 * patient_b.age;
	printf("patient_a.age: %d\n", patient_a.age);

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 01_Structure.exe 01_Structure.c
$ ./01_Structure.exe
patient_a.name: Dupont
patient_b.name: Dupont
patient_a.name: Toto
patient_b.name: Dupont
patient_a.age: 50
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
**`patient_b = patient_a`** recopie tout le contenu de la structure, tableau **`name`** compris : modifier ensuite **`patient_a.name`** avec **`strcpy`** ne change pas **`patient_b.name`**. Un tableau seul, en revanche, ne peut pas être affecté avec **`=`**.
{{< /a_noter >}}

### 12.02 : peut-on retourner l'adresse d'une structure locale ?
<!-- SNIPPET:BEGIN source_file=02_StructureReturn.c id=1242.1_Exemples_12_StructuresEtTypes_02_StructureReturn.c -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `02_StructureReturn.c`**

```c
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct patient_file
{
	char name[25];
	int age;
	float height, weight;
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
	struct patient_file patient = { "Dupont", 25, 180.0f, 85.0f };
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

### 12.03 : que se passe-t-il quand une valeur dépasse la taille d'un champ de bits ?
<!-- SNIPPET:BEGIN source_file=03_BitFields.c id=1242.1_Exemples_12_StructuresEtTypes_03_BitFields.c run=true cflags="-Wno-error=overflow" -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `03_BitFields.c`**

```c
#include <stdio.h>

// Structure of bitfields (43 bits)
// So 6 bytes in total normally!
// But data are aligned onto 4 bytes so total size is 8 bytes.
struct bitfield
{
	int i : 3;
	int j : 10;
	int k : 30;
};

// Test alignment
struct bitfieldshort
{
	int i : 1;
	int j : 1;
	int k : 1;
};

int main(void)
{
	struct bitfield bf;
	bf.i = 8; // In binary: 1000
	          // But we only reserved 3 bits!
	          // The additional bit is discarded.
	bf.j = 2;
	bf.k = 3;

	printf("sizeof(bf) : %d\n", (int)sizeof(bf));
	printf("sizeof(struct bitfield) : %d\n", (int)sizeof(struct bitfield));
	printf("bf.i = %d\n", bf.i);
	printf("bf.j = %d\n", bf.j);
	printf("bf.k = %d\n", bf.k);

	printf("sizeof(bitfieldshort) : %d\n", (int)sizeof(struct bitfieldshort));

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -Wno-error=overflow -o 03_BitFields.exe 03_BitFields.c
03_BitFields.c: In function 'main':
03_BitFields.c:24:16: warning: overflow in conversion from 'int' to 'signed char:3' changes value from '8' to '0' [-Woverflow]
   24 |         bf.i = 8; // In binary: 1000
      |                ^
$ ./03_BitFields.exe
sizeof(bf) : 8
sizeof(struct bitfield) : 8
bf.i = 0
bf.j = 2
bf.k = 3
sizeof(bitfieldshort) : 4
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
**`i`** est un champ signé de 3 bits : **`8`** (**`1000`** en binaire) ne tient pas, seuls les 3 bits de poids faible sont gardés et **`bf.i`** vaut **`0`**. gcc le signale (**`-Woverflow`**). La taille d'une structure de champs de bits dépend du compilateur.
{{< /a_noter >}}

### 12.04 : comment les membres d'une union partagent-ils la même mémoire ?
<!-- SNIPPET:BEGIN source_file=04_Union.c id=1242.1_Exemples_12_StructuresEtTypes_04_Union.c run=true -->
<!--
  GENERATED FILE — DO NOT EDIT.
  This block is automatically regenerated.
-->
**Code source : `04_Union.c`**

```c
#include <stdio.h>

union Union1
{
	int i;
	float f;
};

union Union2
{
	short s;
	char c[2];
};

union Union3
{
	int integer;
	char n[4];
};

int main(void)
{
	union Union1 u;
	u.f = 1.2f;

	printf("u.f = %f\n", u.f);
	printf("u.i (Hex.) = %x\n", u.i);
	printf("u.i (Dec.) = %d\n\n", u.i);

	union Union2 u2;
	u2.s = 64;
	printf("u2.s = %d, u2.c[0] = %d, u2.c[1] = %d\n", u2.s, u2.c[0], u2.c[1]);

	u2.c[0] = 'A';
	u2.c[1] = 'B';
	printf("u2.s = %d, u2.c[0] = %d, u2.c[1] = %d\n", u2.s, u2.c[0], u2.c[1]);

	union Union3 u3;
	u3.integer = 0x04030201;
	printf("\n\nu3.integer = %x\n", u3.integer);
	printf("u3.n[0], u3.n[1], u3.n[2], u3.n[3] = %d, %d, %d, %d\n", u3.n[0], u3.n[1], u3.n[2], u3.n[3]);

	printf("\nAddresses:\n");
	printf("\n\n&u3.integer = %p\n", (void *)&u3.integer);
	printf("&u3.n[0], &u3.n[1], &u3.n[2], &u3.n[3] = %p, %p, %p, %p\n", (void *)&u3.n[0], (void *)&u3.n[1], (void *)&u3.n[2], (void *)&u3.n[3]);

	return 0;
}
```

**Compilation et exécution**

```terminal
$ gcc -Wall -Wextra -Wpedantic -Werror -std=c23 -o 04_Union.exe 04_Union.c
$ ./04_Union.exe
u.f = 1.200000
u.i (Hex.) = 3f99999a
u.i (Dec.) = 1067030938

u2.s = 64, u2.c[0] = 64, u2.c[1] = 0
u2.s = 16961, u2.c[0] = 65, u2.c[1] = 66


u3.integer = 4030201
u3.n[0], u3.n[1], u3.n[2], u3.n[3] = 1, 2, 3, 4

Addresses:


&u3.integer = 000000DEBA7FF6A4
&u3.n[0], &u3.n[1], &u3.n[2], &u3.n[3] = 000000DEBA7FF6A4, 000000DEBA7FF6A5, 000000DEBA7FF6A6, 000000DEBA7FF6A7
```
<p class="run-info">Compiled and executed on 2026-11-17 17:18 from 375c38a.</p>
<!-- SNIPPET:END -->

{{< a_noter >}}
Tous les membres d'une union commencent à la même adresse : **`u.i`** montre les bits du **`float`** **`1.2`** (**`0x3f99999a`**, format IEEE 754), et **`u3.n[0]`** vaut **`1`** parce que le processeur range l'octet de poids faible en premier (*little endian*). Les adresses affichées changent d'une exécution à l'autre.
{{< /a_noter >}}

## Exercices

### Exercice 1
Compléter le programme suivant :

```c
#include <stdio.h>

// NOTE: keep French to stick to exercice.

// Il faut rendre le nouveau type "struct essai" visible dans tout le code
// pour cela on le met ici au debut du code source HORS des fonctions (portée globale)
struct essai
{
  int n;
  float x;
};

// TODO: prototypes des fonctions

int main(void)
{
  // TODO: déclarer une variable toto et l'initialiser

  Afficher(toto);
  // TODO: passer toto pour qu'il soit modifié
  RAZ(...);
  Afficher(toto);

  return 0;
}

// TODO: définitions des fonctions

```

- Écrire une fonction afficher qui affiche les différents champs de la structure passée en argument.
- Écrire une fonction nommée **`RAZ`** permettant de remettre à zéro les 2 champs d'une structure de ce type.
La transmission de l'argument doit se faire par adresse.

### Exercice 2
{{< attention >}}
Il ne faut pas utiliser de variables globales !
{{< /attention >}}

a) Déclarer les structures **`Personne`** et **`Famille`** adéquates pour mémoriser les informations suivantes: 
- Nom de famille 
- Mere(*)
- Pere(*)
- Fille(*)
- Fils(*)

(*) **`Personne`** ayant un prénom et un âge (entier)

b) Déclarer une variable pour la famille Dupont et l'initialiser d'après cette photo de famille :
{{< figure src="/images/FamilleDupont.png#center" >}}

c) Réaliser et tester une fonction **`AfficheAgeTotal`** qui affichera la somme des âges des membres d'une famille.

**Exemple :**
```terminal
Dupont 86
```

d) Écrire une fonction **`UnAnDePlus`** qui ajoute un an à chacun des membres d'une famille. Vérifier son bon fonctionnement dans un programme.

e) Afficher la taille en octets de la variable représentant la famille Dupont.

{{< notion_avancee >}}
f) Réaliser un nouveau projet avec une famille composée d'une mère, d'un père et d'un nombre variable d'enfants auxquels on accèdera par un tableau de pointeurs. Écrire et tester deux fonctions : **`AjouterEnfant(...)`** et **`AfficherFamille(...)`**
{{< /notion_avancee >}}

### Exercice 3
Compléter le programme donné suivant :

```c
#include <stdio.h>

// NOTE: keep French to keep to exercice.

// TODO: prototypes and declarations

int main(void)
{
  ComplexTy c1, c2, resultat;

  c1 = saisie();
  c2 = saisie();

  resultat = somme_complexe(c1, c2);

  printf("\nSomme des deux nombres      : ");
  affiche_complexe(resultat);
  resultat = difference_complexe(c1, c2);
  printf("\nDifference des deux nombres : ");
  affiche_complexe(resultat);

  return 0;
}

// TODO: definitions
```

- Définir le type `ComplexTy` avec 2 membres de type réel : reelle, imaginaire
- Ajouter le code à `scanf pour que la saisie d'un nombres complexe ne se fasse qu'au format (r,i) et encapsuler ce code dans une fonction `Saisie`.
- Ajouter les fonctions appelées pour calculer la somme, et la différence de deux nombres complexes.
- Implémenter une fonction `affiche_complexe(…)` pour afficher un nombre complexe sous la forme `(r, i)`, partie réelle et partie imaginaire.

{{< a_noter>}}
On demande d'écrire les déclarations et les fonctions manquantes.
{{< /a_noter>}}
