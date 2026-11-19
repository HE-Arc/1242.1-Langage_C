---
title: "Chapitre 12 : solutions"
draft: true
weight: 31
---
# Chapitre 12 : solutions

## Solutions
{{< pdf src="/pdfs/1242.1.12_StructuresEtType_Correction.pdf" >}}

### `Exercice1`
```c
//
// Author: OHU
// Date: 2014
#include <stdio.h>

// NOTE: keep French to stick to exercice.

// Il faut rendre le nouveau type "struct essai" visible dans tout le code
// pour cela on le met ici au debut du code source HORS des fonctions (port�e globale)
struct essai
{
	int n;
	float x;
};

// prototypes des fonctions
void Afficher(struct essai);
void RAZ(struct essai *);  // on doit avoir l'adresse (un pointeur sur) l'argument pour modifier son contenu

int main(void)
{
	struct essai maVariable;    // declaration d'une VARIABLE maVariable  de type     struct essai
	maVariable.n = 13;
	maVariable.x = -8.99;

	Afficher(maVariable);
	RAZ(&maVariable);
	Afficher(maVariable);

	return 0;
}

void Afficher(struct essai toto)
{
	printf("champ n: %d\n", toto.n);   // toto est une variable, avec l'operateur .  on accede a son champ n
	printf("champ x: %f\n", toto.x);
}

void RAZ(struct essai *ptrToto)        // on doit avoir l'adresse (un pointeur sur l'argument) pour modifier son contenu
{
	ptrToto->n = 0;     // on accede au champ de la variable pointee par ptrToto avec l'operateur d'indirection  ->
	ptrToto->x = 0.0;
	(*ptrToto).x = 0.0;   // est aussi correct
}
```

### `Exercice2`
```c
#include <stdio.h>

// NOTE: keep French and coding style to stick to exercices

// On définit ici le type "struct Personne" pour le type "struct Famille"
struct Personne
{
	char *prenom; // plus flexible que char prenom[32] par exemple
	unsigned short  age;
};

struct Famille
{
	char *nom;
	struct Personne pere;
	struct Personne mere;
	struct Personne fils;
	struct Personne fille;
};

// prototypes des fonctions
void affichageAgeTotal(struct Famille);
void unAnDePlus(struct Famille *);

int main(void)
{
	// déclaration et initialisation d'une VARIABLE de type struct Famille
	struct Famille uneFamille =
	{
			"Dupont",     	//champ nom de la Famille
			{"Jean", 38}, 	//champ pere (struct imbriquée --> accolade imbriquée)
			{"Eva",  36}, 	//champ mere
			{"Emma", 8},
			{"Kevin",4}
	};

	affichageAgeTotal(uneFamille); 	//appel avec la variable en argument
	unAnDePlus(&uneFamille);       	//appel avec l'adresse de uneFamille
	affichageAgeTotal(uneFamille);

	printf("La famille %s ", uneFamille.nom);
	printf("occupe %d octets\n", sizeof(uneFamille));

	return 0;
}
/* la structure passee en argument par main() est copiee. Si la
	 structure est grande, il est plus rapide de passer son adresse */
void affichageAgeTotal(struct Famille copie)
{
	int ageTotal = copie.pere.age + copie.mere.age +
		copie.fils.age + copie.fille.age;
	printf("L'age total de la famille %s est de %d ans\n", copie.nom, ageTotal);
}

// on doit avoir l'adresse (un pointeur sur) l'argument pour modifier son contenu
void unAnDePlus(struct Famille *ptrSurFamille)
{
	// puisque l'on a un pointeur, il faut employer l'opérateur ->

	ptrSurFamille->pere.age++;    // ou (*ptrSurFamille).pere.age++;
	ptrSurFamille->mere.age++;    // ou (*ptrSurFamille).mere.age++;
	ptrSurFamille->fils.age++;    // ou ...
	ptrSurFamille->fille.age++;
}
```

### `Exercice3`
```c
#include <stdio.h>

// NOTE: keep French to keep to exercice.

typedef struct
{
	float reelle;
	float imaginaire;
} ComplexeTy;

// Prototypes des fonctions
ComplexeTy saisie(void);
ComplexeTy somme_complexe(ComplexeTy a, ComplexeTy b);
ComplexeTy difference_complexe(ComplexeTy a, ComplexeTy b);
void affiche_complexe(ComplexeTy c);

int main(void)
{
	ComplexeTy c1, c2, resultat;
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

ComplexeTy saisie(void)
{
	int status = 0;
	const int nbExpectedValues = 2;
	ComplexeTy nouveau;
	do
	{
		printf("Donner la valeur d'un nombre complexe (r,i): ");
		status = scanf("(%f,%f)", &nouveau.reelle, &nouveau.imaginaire);

		// IMPORTANT: fflush(stdin) does not always work!
		// It is strongly advised NOT to use it
		// fflush(stdin);
		// Instead, empty the buffer "manually"
		{
			int c;
			do
			{
				c = getchar();
			} while (c != '\n' && c != EOF);
		}

		// BIIIP to let user know when there is a problem
		if (status != nbExpectedValues)
		{
			printf("\a");
		}
	} while (status != nbExpectedValues);

	return nouveau;       // COPIE de la variable renvoyée au main
}

ComplexeTy somme_complexe(ComplexeTy a, ComplexeTy b)
{
	ComplexeTy c;

	c.reelle = a.reelle + b.reelle;
	c.imaginaire = a.imaginaire + b.imaginaire;

	return c;
}

ComplexeTy difference_complexe(ComplexeTy a, ComplexeTy b)
{
	ComplexeTy c;

	c.reelle = a.reelle - b.reelle;
	c.imaginaire = a.imaginaire - b.imaginaire;

	return c;
}

void affiche_complexe(ComplexeTy c)
{
	printf("(%f,%f)\n", c.reelle, c.imaginaire);
}
```
