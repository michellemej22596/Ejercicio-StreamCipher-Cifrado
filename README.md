# Stream Cipher Implementation (XOR-based)

## Descripción

Este proyecto implementa un **Stream Cipher simple basado en XOR** utilizando un generador pseudoaleatorio determinístico en Python.

El objetivo es comprender el funcionamiento básico de los cifrados de flujo, su relación con el keystream y analizar sus implicaciones de seguridad.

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

[
C = P \oplus KS
]

Donde:

* `P` = plaintext
* `KS` = keystream generado a partir de una clave (seed)
* `C` = ciphertext

El descifrado utiliza la misma operación:

[
P = C \oplus KS
]

Debido a que XOR es simétrico.

---

## Implementación del Keystream

El keystream se genera utilizando:

* `hashlib.sha256` para convertir la clave en un entero estable
* `random.Random` como PRNG determinístico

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
* Funciona con distintos tamaños de mensaje

---

# Análisis de Seguridad

## 1. Variación de la clave

Cambiar la clave cambia el estado inicial del PRNG, generando un keystream distinto y por lo tanto un ciphertext diferente.

Esto es correcto y esperado en un stream cipher.

---

## 2. Reutilización del Keystream

Si se cifra más de un mensaje con la misma clave:

C1​=P1​⊕KS
C2​=P2​⊕KS

Un atacante puede calcular:

C1​⊕C2​=P1​⊕P2​

Esto filtra información directa sobre los mensajes.

Si el atacante conoce parte de uno de los plaintexts, puede recuperar partes del otro.

Por esta razón, en sistemas reales:

> Nunca se debe reutilizar el mismo keystream.

---

## 3. Longitud del Keystream

* Si el keystream es más corto y se repite, introduce patrones vulnerables.
* En esta implementación, el keystream tiene exactamente la misma longitud que el mensaje.
* Sin embargo, reutilizar la misma seed sigue siendo inseguro.

---

## 4. Consideraciones Prácticas

Esta implementación es educativa. No debe usarse en producción.

Limitaciones:

1. `random.Random` no es criptográficamente seguro.
2. No hay autenticación del mensaje.
3. Es vulnerable a bit-flipping (malleabilidad).
4. Reutilizar la seed rompe la confidencialidad.

En sistemas reales se utilizan:

* ChaCha20
* AES-CTR
* AES-GCM (con autenticación)

---

# Reflexión Técnica
Este ejercicio demuestra que:

* Un stream cipher es conceptualmente simple (XOR + keystream).
* La seguridad depende completamente de la calidad y unicidad del keystream.
* Reutilizar keystream equivale a reutilizar un One-Time Pad.
* La autenticación es necesaria para evitar modificaciones maliciosas del ciphertext.

Los cifrados modernos como ChaCha20-Poly1305 resuelven estos problemas incorporando:

* Nonce único por mensaje
* Generación segura de keystream
* Tag de autenticación

---

## Conclusión

Este proyecto permite entender de forma práctica:

* Cómo funciona un stream cipher.
* Por qué la reutilización de keystream es peligrosa.
* La importancia de autenticación en criptografía moderna.