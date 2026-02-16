# Stream Cipher Implementation (XOR-based)

## Descripción

Este proyecto implementa un **Stream Cipher simple basado en XOR** utilizando un generador pseudoaleatorio determinístico en Python.

El objetivo es comprender el funcionamiento básico de los cifrados de flujo, su relación con el keystream y analizar sus implicaciones de seguridad desde una perspectiva práctica y teórica.

---

## Estructura del Proyecto

```
stream-cipher/
│
├── stream_cipher.py
├── test_stream_cipher.py
└── README.md
```

---

## Funcionamiento

El cifrado se basa en la operación:

```
C = P ⊕ KS
```

Donde:

* `P` = plaintext
* `KS` = keystream generado a partir de una clave (seed)
* `C` = ciphertext

El descifrado utiliza la misma operación:

```
P = C ⊕ KS
```

Debido a que XOR es una operación simétrica y reversible.

---

## Implementación del Keystream

El keystream se genera utilizando:

* `hashlib.sha256` para convertir la clave en un entero estable.
* `random.Random` como PRNG determinístico.

El estado inicial del PRNG depende directamente del hash SHA-256 de la clave, por lo que cualquier cambio en la seed altera completamente el keystream generado.

Propiedad importante:

> Misma clave → mismo keystream
> Clave distinta → keystream distinto

---

## Ejemplo de Uso

```python
from stream_cipher import encrypt, decrypt

key = "mi_clave_segura"
message = "Hola UVG"

cipher = encrypt(message, key)

print("Cipher (hex):", cipher.hex())
print("Decrypted:", decrypt(cipher, key))
```

Ejemplo de salida:

```
Cipher (hex): 8ea4955ada28aca8
Decrypted: Hola UVG
```

---

## Pruebas

Para ejecutar las pruebas unitarias:

```bash
python -m unittest -v
```

Las pruebas verifican:

* Correcto cifrado y descifrado (roundtrip)
* Diferentes claves generan distinto ciphertext
* Misma clave produce resultado determinístico
* Funcionamiento con distintos tamaños de mensaje

---

# Análisis de Seguridad

## 1. Variación de la clave

Cambiar la clave cambia el estado inicial del PRNG, generando un keystream distinto y por lo tanto un ciphertext diferente.

Esto es correcto y esperado en un stream cipher, ya que la seguridad depende directamente de la unicidad del keystream.

---

## 2. Reutilización del Keystream

Si se cifran dos mensajes distintos con la misma clave:

```
C1 = P1 ⊕ KS
C2 = P2 ⊕ KS
```

Un atacante puede calcular:

```
C1 ⊕ C2 = P1 ⊕ P2
```

Esto elimina el keystream y expone la relación directa entre los plaintexts.

### Demostración práctica

```python
from stream_cipher import encrypt, xor_bytes

key = "misma_clave"
p1 = b"AAAA"
p2 = b"BBBB"

c1 = encrypt(p1, key)
c2 = encrypt(p2, key)

print("C1 XOR C2:", xor_bytes(c1, c2))
```

El resultado equivale a `P1 ⊕ P2`, demostrando la vulnerabilidad cuando se reutiliza el keystream.

Por esta razón:

> Nunca se debe reutilizar el mismo keystream en un sistema real.

---

## 3. Longitud del Keystream

* Si el keystream es más corto que el mensaje y se repite, introduce patrones vulnerables similares a un Vigenère mal implementado.
* En esta implementación, el keystream tiene exactamente la misma longitud que el mensaje.
* Sin embargo, reutilizar la misma seed entre distintos mensajes sigue siendo inseguro.

---

## 4. Consideraciones Prácticas

Esta implementación es exclusivamente educativa y no debe utilizarse en producción.

Limitaciones:

1. `random.Random` no es criptográficamente seguro.
   El estado interno del PRNG puede predecirse si se observa suficiente salida.

2. No existe autenticación del mensaje.
   Es vulnerable a bit-flipping (malleabilidad).

3. Reutilizar la seed rompe la confidencialidad.

4. No se utiliza nonce o IV único por mensaje.

En sistemas reales se utilizan cifrados autenticados (AEAD), como:

* ChaCha20-Poly1305
* AES-GCM
* AES-CTR con MAC adecuado

---

# Reflexión Técnica

Este ejercicio demuestra que un stream cipher es conceptualmente simple: XOR + keystream.

Sin embargo, también evidencia que la seguridad depende completamente de:

* La calidad criptográfica del generador.
* La unicidad del keystream.
* La incorporación de autenticación.

Reutilizar keystream equivale a reutilizar un One-Time Pad, lo cual rompe completamente la confidencialidad.

En comparación con implementaciones modernas como ChaCha20, este diseño carece de:

* Uso de nonce único por mensaje.
* Separación formal de claves.
* Resistencia criptográfica demostrada frente a recuperación de estado.
* Tag de autenticación integrado.

Cifrados modernos como ChaCha20-Poly1305 incorporan generación segura de keystream y autenticación, resolviendo estas debilidades estructurales.

---

## Conclusión

Este proyecto permite comprender de manera práctica:

* Cómo funciona un stream cipher basado en XOR.
* Por qué la reutilización de keystream es peligrosa.
* La diferencia entre un modelo educativo y un cifrado moderno estandarizado.
* La importancia de la autenticación en criptografía contemporánea.

---

## Autoría

Michelle Angel de María Mejía Villela

Se utilizó ChatGPT (OpenAI, 2025) como herramienta de apoyo para clarificación conceptual, manteniendo validación independiente de los conceptos criptográficos.