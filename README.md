# Finnish identity code claim audit

This audit tool compares documentation claims with static Python call evidence. It does not execute inspected code or contact a registry. Findings are prompts for human review.

## Usage

```
hetu-validation-claim-audit audit . --json
python3 -m hetu_validation_claim_audit audit . --verbose
```

The `--ignore` option accepts a path prefix and may be repeated. Use `--fail-on medium` to include test-only findings in the failure threshold. Exit status is 0 for pass, 2 for findings at the threshold, and 1 for usage or I/O errors.

Finding identifiers:

```
documented-hetu-validation-claim-false
documented-no-hetu-validation-claim-false
```

## Differentiation

  - checking whether input is checked at all (the generic validation family)
  - checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
  - checking whether a version string is a well-formed semantic version (the semver-validation family)
  - checking whether a hardware address string is well-formed (the MAC-address-validation family)
  - checking whether a business identifier code string is well-formed (the BIC-validation family)
  - checking whether a cron-expression string is well-formed (the cron-expression-validation family)
  - turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
  - checking whether anything runs on a schedule (the scheduled-execution family)
  - checking whether a date string is well-formed (the date-validation family)
  - checking whether a call times out (the timeout family)
  - checking whether a payment is processed (the payment-processing family)
  - reading a card number out of a document (the credit-card-extraction family)
  - checking whether a user is authenticated (the auth family)
  - hashing a password (the password-hashing family)
  - generating a password (the password-generation family)
  - encrypting a PDF (the PDF-encryption family)
  - sending an email (the email-sending family)
  - sending a text message (the SMS-sending family)
  - reading data out of a document (the document-extraction family)
  - scanning a barcode (the barcode-scanning family)
  - checking whether a password is strong (the password-strength family)
  - checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
  - checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
  - checking whether a domain name is well-formed (the domain-validation family)
  - checking whether a web address is well-formed (the URL-validation family)
  - checking whether an IP address is well-formed (the IP-validation family)
  - parsing JSON (the JSON-parsing family)
  - matching a regular expression (the regex family)
  - parsing a URL (the URL-parsing family)
  - fetching a URL (the URL-fetching family)
  - resolving a domain name (the DNS family)
  - generating a barcode (the barcode-generation family)
  - reading an account number out of a document (the account-extraction family)
  - reading a vehicle identification number out of a document (the VIN-extraction family)
  - decoding a vehicle identification number (the VIN-decoding family)
  - looking up a vehicle identification number's history (the VIN-history-lookup family)
  - checking whether a hex color string is well-formed (the hex-color-validation family)
  - checking whether a chemical registry number string is well-formed (the CASRN-validation family)
  - checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an idnr)
  - checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about an idnr)
  - looking up a securities identifier's record (the ISIN-record-query family)
  - reading a securities identifier out of a document (the ISIN-extraction family)
  - checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about an idnr)
  - checking whether a device identifier string is well-formed (the IMEI-validation family)
  - checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
  - checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
  - checking whether a music number string is well-formed (the ISMN-validation family)
  - checking whether an audiovisual number string is well-formed (the ISAN-validation family)
  - checking whether a release identifier string is well-formed (the GRid-validation family)
  - checking whether a serial number string is well-formed (the generic-serial-number family)
  - checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
  - looking up a financial instrument identifier's record (the FIGI-record-query family)
  - reading a financial instrument identifier out of a document (the FIGI-extraction family)
  - checking whether a recording code string is well-formed (the ISRC-validation family)
  - checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
  - checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
  - checking whether a Tron address string is well-formed (the Tron-address-validation family)
  - checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
  - checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
  - checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
  - checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
  - checking whether a private key string is well-formed (the private-key-validation family)
  - looking up a balance or transactions on a block explorer (the block-explorer family)
  - generating an address (the address-generation family)
  - reading an address out of a document (the address-extraction family)
  - confirming receipt of a payment (the payment-receipt family)
  - reading a spreadsheet (the spreadsheet-reading family)
  - generating a spreadsheet (the spreadsheet-generation family)
  - reading a Word document (the Word-reading family)
  - generating a Word document (the Word-generation family)
  - reading a presentation (the presentation-reading family)
  - generating a presentation (the presentation-generation family)
  - reading a PDF (the PDF-reading family)
  - generating a PDF (the PDF-generation family)
  - splitting a PDF (the PDF-splitting family)
  - rotating a PDF (the PDF-rotation family)
  - filling a PDF form (the PDF-form-filling family)
  - watermarking a PDF (the PDF-watermarking family)
  - redacting a PDF (the PDF-redaction family)
  - compressing a PDF (the PDF-compression family)
  - annotating a PDF (the PDF-annotation family)
  - checking whether a container number string is well-formed (the container-number-validation family)
  - checking whether a ship number string is well-formed (the IMO-validation family)
  - checking whether a subscriber identity string is well-formed (the IMSI-validation family)
  - checking whether a tax identifier string is well-formed (the VATIN-validation family)
  - checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
  - checking whether a classification string is well-formed (the classification-validation family)
  - checking whether a six-character classification string is well-formed (the CFI-validation family)
  - checking whether a string is a well-formed digital object identifier string (the doi family)
  - checking whether a string is a well-formed handle-system string (the handle family)
  - checking whether a string is a well-formed archival resource key (the ark family)
  - checking whether a string is a well-formed preprint identifier string (the arxiv family)
  - checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any all-digit string, so a bare PMID call accepts any all-digit idnr without judging anything about it)
  - checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
  - checking whether a string is a well-formed researcher identifier string (the orcid family)
  - checking whether an 11-digit Croatian personal identification number string is well-formed (the OIB-validation family — an OIB is an 11-digit identifier with the same ISO 7064 MOD 11,10 check digit and no repeat rule and no first-digit rule, so it accepts every well-formed example, and judging one says nothing about an idnr)
  - checking whether an 11-digit Norwegian birth number string is well-formed (the fødselsnummer-validation family — a fødselsnummer has two weighted mod-11 check digits and a date leg, and judging one says nothing about an idnr)
  - checking whether an 8-digit Danish company number string is well-formed (the CVR-validation family — a CVR has a single weighted mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a 10- or 12-digit Russian taxpayer number string is well-formed (the INN-validation family — an INN has a weighted mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a 13- or 15-digit Russian company registration number string is well-formed (the OGRN-validation family — an OGRN has a mod-11-mod-10 or mod-13 check digit, and judging one says nothing about an idnr)
  - checking whether an 11-digit Turkish personal identity number string is well-formed (the TC-Kimlik-validation family — a TC Kimlik has two weighted mod-10 check digits, and judging one says nothing about an idnr)
  - checking whether a 12-digit Indian personal identity number string is well-formed (the Aadhaar-validation family — an Aadhaar has a single Verhoeff check digit, and judging one says nothing about an idnr)
  - checking whether an 18-character Chinese tax number string is well-formed (the USCC-validation family — a USCC has a weighted mod-31 check digit, and judging one says nothing about an idnr)
  - checking whether a 9-digit Australian company identifier string is well-formed (the ACN-validation family — an ACN has a single mod-10 weighted check digit, and judging one says nothing about an idnr)
  - checking whether an 11-digit Australian business identifier string is well-formed (the ABN-validation family — an ABN has two mod-89 check digits at the front, and judging one says nothing about an idnr)
  - checking whether a 9-digit Australian tax file number string is well-formed (the TFN-validation family — a TFN has a different weighted check, and judging one says nothing about an idnr)
  - checking whether an 8- or 9-character Chilean tax number string is well-formed (the RUT-validation family — a RUT has a mod-11 check digit that can be the letter K, and judging one says nothing about an idnr)
  - checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF has two mod-11 check digits, and judging one says nothing about an idnr)
  - checking whether a 14-digit Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ has a different check-digit algorithm at a different length, and judging one says nothing about an idnr)
  - checking whether a 10- or 11-digit German Steuernummer string is well-formed (the Steuernummer-validation family — a Steuernummer has per-state structure and no repeat rule, and it accepts the probe '36574261890' with an incorrect check digit, the all-zero '00000000000', and the short '3657426180', so judging one says nothing about an idnr)
  - checking whether a 9-digit German VAT number string is well-formed (the USt-IdNr family — a USt-IdNr has the same ISO 7064 MOD 11,10 check but a 'DE' prefix and a different length, and judging one says nothing about an idnr)
  - checking whether a German business identification number string is well-formed (the W-IdNr family — a W-IdNr is 'DE' + 9 digits + '-' + a 5-digit distinguishing number, and judging one says nothing about an idnr)
  - checking whether an 11-digit German tax number string is well-formed (the idnr family — an IdNr is an 11-digit German tax number with a repeat rule and a single ISO 7064 MOD 11,10 check digit and no date leg, and judging one says nothing about a hetu; the R345 family)
  - checking whether a 13-digit Korean resident registration number string is well-formed (the RRN-validation family — an RRN has a date leg and a weighted mod-11 check, and judging one says nothing about an idnr; a later-round candidate from the country-ID vein)
  - checking whether an 8-digit Ukrainian company identifier string is well-formed (the EDRPOU-validation family — an EDRPOU code has a different check, and judging one says nothing about an idnr; a later-round candidate from the country-ID vein)
  - checking whether an 11-digit Argentine tax identifier string is well-formed (the CUIT-validation family — a CUIT has a different check, and judging one says nothing about an idnr; a later-round candidate from the country-ID vein)
  - checking whether a 9-digit Norwegian VAT number string is well-formed (the MVA-validation family — an MVA number has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a 10-digit Danish personal number string is well-formed (the CPR-validation family — a CPR number has a mod-11 check digit and a date leg, and judging one says nothing about an idnr)
  - checking whether an 11-digit Norwegian account number string is well-formed (the kontonr-validation family — a kontonr has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a 9-digit Norwegian organisation number string is well-formed (the orgnr-validation family — an orgnr has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a 10-digit Turkish tax number string is well-formed (the VKN-validation family — a VKN has a mod-10 check digit, and judging one says nothing about an idnr)
  - checking whether a 13-digit trade item number string is well-formed (the EAN-validation family — an EAN is a GTIN with a mod-10 check digit, and judging one says nothing about an idnr)
  - checking whether a 10- or 13-digit book number string is well-formed (the ISBN-validation family — an ISBN has a mod-10 or mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether an 8-digit serial publication number string is well-formed (the ISSN-validation family — an ISSN has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a 16-digit researcher identifier string is well-formed (the ISNI-validation family — an ISNI has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a textual work identifier string is well-formed (the ISTC-validation family — an ISTC has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a life-science identifier string is well-formed (the LSID-validation family — an LSID is a URN with no check digit, and judging one says nothing about an idnr)
  - checking whether a virtual authority file identifier string is well-formed (the VIAF-validation family — a VIAF identifier has no check digit, and judging one says nothing about an idnr)
  - checking whether a string is a well-formed GND identifier string (the GND-validation family — is_gnd returns True for the docstring example '36574261809', the incorrect-check-digit probe '36574261890', and the short probe '3657426180', a false friend, not an idnr judgement)
  - checking whether a research organisation identifier string is well-formed (the ROR-validation family — a ROR identifier has no check digit, and judging one says nothing about an idnr)
  - checking whether a research resource identifier string is well-formed (the RRID-validation family — an RRID has no check digit, and judging one says nothing about an idnr)
  - checking whether a Wikidata identifier string is well-formed (the Wikidata-validation family — a Wikidata Q-identifier has no check digit, and judging one says nothing about an idnr)
  - checking whether an OpenAlex identifier string is well-formed (the OpenAlex-validation family — an OpenAlex identifier has no check digit, and judging one says nothing about an idnr)
  - checking whether a HAL archive identifier string is well-formed (the HAL-validation family — a HAL identifier has no check digit, and judging one says nothing about an idnr)
  - checking whether an Ensembl gene identifier string is well-formed (the Ensembl-validation family — an Ensembl identifier has no check digit, and judging one says nothing about an idnr)
  - checking whether a uniform resource name string is well-formed (the URN-validation family — a URN has no check digit, and judging one says nothing about an idnr)
  - checking whether a persistent URL string is well-formed (the PURL-validation family — a PURL has no check digit, and judging one says nothing about an idnr)
  - checking whether a SHA-1 hash string is well-formed (the SHA1-validation family — a SHA-1 hash is 40 hex characters with no check digit, and judging one says nothing about an idnr)
  - checking whether a UUID string is well-formed (the UUID-validation family — a UUID has a version and variant layout with no check digit, and judging one says nothing about an idnr)
  - checking whether an email address string is well-formed (the email-validation family — an email address has no check digit, and judging one says nothing about an idnr)
  - checking whether a phone number string is well-formed (the phone-validation family — an E.164 phone number has no check digit, and judging one says nothing about an idnr)
  - checking whether a 6-digit UK bank sort code string is well-formed (the sort-code-validation family — a sort code is format-only with no check digit, and judging one says nothing about an idnr)
  - checking whether a 9-digit US bank routing number string is well-formed (the routing-number-validation family — a routing number has a mod-10 check digit, and judging one says nothing about an idnr)
  - checking whether an integrated circuit card identifier string is well-formed (the ICCID-validation family — an ICCID has a Luhn check digit, and judging one says nothing about an idnr)
  - checking whether a 10-digit UK health service number string is well-formed (the NHS-number-validation family — an NHS number has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a 15-digit French national identity number string is well-formed (the NIR-validation family — a NIR number has a mod-97 check key, and judging one says nothing about an idnr)
  - checking whether a Spanish identity document string is well-formed (the DNI-NIE-validation family — a DNI/NIE has a letter check character, and judging one says nothing about an idnr)
  - checking whether a Spanish company tax number string is well-formed (the CIF-validation family — a CIF has a mod-10 check digit, and judging one says nothing about an idnr)
  - checking whether a 16-character Italian tax code string is well-formed (the codice-fiscale-validation family — a codice fiscale has a mod-26/mod-10 check character, and judging one says nothing about an idnr)
  - checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL has a date leg and a mod-10 check digit, and judging one says nothing about an idnr)
  - checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP has a weighted mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a Czech birth number string is well-formed (the rodne-cislo-validation family — a rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a Slovak birth number string is well-formed (the Slovak-rodne-cislo-validation family — a Slovak rodné číslo has a date leg and a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a Hungarian personal identifier string is well-formed (the szemelyi-validation family — a Hungarian personal number has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a 13-digit Romanian personal code string is well-formed (the CNP-validation family — a CNP has a date leg and a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a 10-digit Bulgarian personal number string is well-formed (the EGN-validation family — an EGN has a date leg and a weighted mod-10 check digit, and judging one says nothing about an idnr)
  - checking whether a 9-digit Greek tax number string is well-formed (the AFM-validation family — an AFM has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a 9-digit Portuguese tax number string is well-formed (the NIF-validation family — a Portuguese NIF has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether an 11-digit Belgian national number string is well-formed (the Belgian-national-number-validation family — a Belgian national number has a date leg and a mod-97 check, and judging one says nothing about an idnr)
  - checking whether a 9-digit Dutch citizen service number string is well-formed (the BSN-validation family — a BSN has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a 13-digit Swiss social security number string is well-formed (the AHV-validation family — an AHV number has a mod-10 check digit, and judging one says nothing about an idnr)
  - checking whether a 10-digit Austrian social security number string is well-formed (the SVNR-validation family — an SVNR has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether an Irish personal public service number string is well-formed (the PPSN-validation family — a PPSN has a letter check character, and judging one says nothing about an idnr)
  - checking whether a UK national insurance number string is well-formed (the NINO-validation family — a NINO is two letters + six digits + a letter with no check digit, and judging one says nothing about an idnr)
  - checking whether a 9-digit US social security number string is well-formed (the SSN-validation family — an SSN is format-only with area/group/serial rules and no check digit, and judging one says nothing about an idnr)
  - checking whether a 9-digit US employer identifier string is well-formed (the EIN-validation family — an EIN is format-only with no check digit, and judging one says nothing about an idnr)
  - checking whether a 9-digit US individual taxpayer number string is well-formed (the ITIN-validation family — an ITIN is format-only with no check digit, and judging one says nothing about an idnr)
  - checking whether a 9-digit Canadian social insurance number string is well-formed (the SIN-validation family — a SIN has a Luhn check digit, and judging one says nothing about an idnr)
  - checking whether an 18-character Mexican personal code string is well-formed (the CURP-validation family — a CURP has a mod-10 check digit, and judging one says nothing about an idnr)
  - checking whether a 13-character Mexican tax register string is well-formed (the RFC-validation family — an RFC has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a 12-digit Japanese individual number string is well-formed (the My-Number-validation family — a My Number has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether an 18-character Chinese resident identity number string is well-formed (the Chinese-resident-ID-validation family — a Chinese resident ID has a date leg and a mod-11 check character, and judging one says nothing about an idnr)
  - checking whether a 10-character Indian tax account number string is well-formed (the PAN-validation family — a PAN has a mod-10 check character, and judging one says nothing about an idnr)
  - checking whether a 15-character Indian goods and services tax number string is well-formed (the GSTIN-validation family — a GSTIN has a mod-36 check character, and judging one says nothing about an idnr)
  - checking whether an 8- or 9-digit New Zealand Inland Revenue number string is well-formed (the IRD-validation family — an IRD number has a different check, and judging one says nothing about an idnr)
  - checking whether a 13-digit South African identity number string is well-formed (the South-African-ID-validation family — a South African ID has a date leg and a Luhn check digit, and judging one says nothing about an idnr)
  - checking whether a 9-digit Israeli identity number string is well-formed (the Israeli-ID-validation family — an Israeli ID has a Luhn check digit, and judging one says nothing about an idnr)
  - checking whether a 14-digit Egyptian national identity number string is well-formed (the Egyptian-national-ID-validation family — an Egyptian national ID has a date leg and a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether a Moroccan identity card number string is well-formed (the CIN-validation family — a CIN is format-only with no check digit, and judging one says nothing about an idnr)
  - checking whether an 11-digit Nigerian national identity number string is well-formed (the NIN-validation family — a NIN has a mod-11 check digit, and judging one says nothing about an idnr)
  - checking whether an 8-digit Kenyan identity number string is well-formed (the Kenyan-ID-validation family — a Kenyan ID is format-only with no check digit, and judging one says nothing about an idnr)
  - checking whether a string passes the Verhoeff check on its own (the verhoeff family — Verhoeff is a check-digit algorithm, not an identifier judgement, and it happens to accept the docstring example '36574261809' and 73 of 780 generated well-formed examples, so a bare algorithm pass says nothing about an idnr)
  - checking whether a string passes the Damm check on its own (the damm family — Damm is a check-digit algorithm, not an identifier judgement, and it rejects the docstring example '36574261809', so a bare algorithm pass says nothing about an idnr)
  - checking whether a string passes the Luhn check on its own (the luhn family — Luhn is a check-digit algorithm, not an identifier judgement, and it rejects the docstring example '36574261809', so a bare algorithm pass says nothing about an idnr)
  - checking whether a string passes the ISO 7064 MOD 11,10 check on its own (the iso7064-mod-11-10 family — ISO 7064 MOD 11,10 is a check-digit algorithm, not an identifier judgement, and it happens to accept the 10-digit '3657426180' and the VAT number '136695976', so a bare algorithm pass says nothing about an idnr)
  - checking whether a string passes the ISO 7064 MOD 11,2 check on its own (the iso7064-mod-11-2 family — ISO 7064 MOD 11,2 is a check-digit algorithm, not an identifier judgement, and judging one says nothing about an idnr)
  - checking whether a string passes the ISO 7064 MOD 37,36 check on its own (the iso7064-mod-37-36 family — ISO 7064 MOD 37,36 is a check-digit algorithm, not an identifier judgement, and judging one says nothing about an idnr)
  - checking whether a string passes the ISO 7064 MOD 37,2 check on its own (the iso7064-mod-37-2 family — ISO 7064 MOD 37,2 is a check-digit algorithm, not an identifier judgement, and judging one says nothing about an idnr)
  - looking up a taxpayer's record by their tax number over the network (the taxpayer-record-lookup family — a registry query says the number belongs to that taxpayer, not whether the string itself is well-formed, and it needs the network)
  - looking a person up by their IdNr number (the record-lookup family)
  - reading an IdNr number out of text or a document (the extraction family)
  - generating an IdNr number (the generation family)

## Limitations

```
validate hetu
```

The bare wording above is deliberately an HETUVALIDATION wording: In tool docs it almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name a manual step in a runbook ("check the number before filing"), not code, so a doc that means that is a false positive the tool flags for a human.

```
hetu validation
```

The bare wording above is deliberately an HETUVALIDATION wording: In tool docs it almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name a validation feature listed in a roadmap, not one the tool implements, so a doc that means that is a false positive the tool flags for a human.

```
hetu validator
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names software which judges whether Finnish identity-code strings are well-formed hetu numbers, but it can also name a hosted web page that checks a pasted value, not the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
hetu check
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed, so a doc that means that is a false positive the tool flags for a human.

```
check hetu
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
verify hetu
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
hetu verification
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
validate hetu number
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
hetu number validation
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name a spec section with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
valid hetu
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names a Finnish identity-code string that passed a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
hetu is valid
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names the outcome of a validity judgement, but it can also name example output text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
hetu is invalid
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names the outcome of a validity judgement, but it can also name example error text in docs, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
hetu validity
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names whether a Finnish identity-code string is a well-formed hetu, but it can also name a config flag or a column name, with no validation call behind it, so a doc that means that is a false positive the tool flags for a human.

```
hetu format validation
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
validate hetu format
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string has the right shape, but it can also name a format description in docs, with no validation code behind it, so a doc that means that is a false positive the tool flags for a human.

```
hetu validation check
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name a checklist item in a review process, not code, so a doc that means that is a false positive the tool flags for a human.

```
check hetu number
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name a manual step in a runbook, not code, so a doc that means that is a false positive the tool flags for a human.

```
hetu number check
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed, so a doc that means that is a false positive the tool flags for a human.

```
verify hetu number
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string, so a doc that means that is a false positive the tool flags for a human.

```
hetu number verification
```

The bare wording above is deliberately an HETUVALIDATION wording: It almost always names judging whether a Finnish identity-code string is a well-formed hetu, but it can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code, so a doc that means that is a false positive the tool flags for a human.

```
hetu
```

The wording above is deliberately NOT in the wording lists: On its own it names the number, not a judgement about it — a doc saying only "hetu" claims nothing about validation, so the tool does not flag it.

```
hetu number
```

The wording above is deliberately NOT in the wording lists: On its own it names the number, not a judgement about it — a doc saying only "hetu number" claims nothing about validation, so the tool does not flag it.

```
finnish personal identity code
```

The wording above is deliberately NOT in the wording lists: On its own it names a class of numbers, not a judgement about one — a doc saying only "finnish personal identity code" claims nothing about validation, so the tool does not flag it.

```
henkilotunnus
```

The wording above is deliberately NOT in the wording lists: On its own it names the number in Finnish, not a judgement about it — a doc saying only "henkilotunnus" claims nothing about validation, so the tool does not flag it.

```
check character
```

The wording above is deliberately NOT in the wording lists: On its own it names a concept, not a judgement — a doc saying only "check character" claims nothing about validation, so the tool does not flag it.

```
mod 31
```

The wording above is deliberately NOT in the wording lists: On its own it names an algorithm, not a judgement — a doc saying only "mod 31" claims nothing about validation, so the tool does not flag it.

```
century sign
```

The wording above is deliberately NOT in the wording lists: On its own it names a part of the number, not a judgement — a doc saying only "century sign" claims nothing about validation, so the tool does not flag it.

```
individual number
```

The wording above is deliberately NOT in the wording lists: On its own it names a part of the number, not a judgement — a doc saying only "individual number" claims nothing about validation, so the tool does not flag it.

```
temporary identifier
```

The wording above is deliberately NOT in the wording lists: On its own it names a class of numbers, not a judgement about one — a doc saying only "temporary identifier" claims nothing about validation, so the tool does not flag it.

A doc quoting the docstring example '131052-308T' is not evidence of validation code — the number is an example, not a call.

The tool judges well-formedness only, never whether any person with that number exists or is registered.

A well-formed HETU says nothing about the person beyond the birth date and sex the number itself encodes — and the library never extracts either.

Every well-formed HETU is accepted by NO other stdnum module — a sibling acceptance never happens for a well-formed HETU, the opposite of the IdNr family, where six other modules accept the valid IdNr.

Verhoeff passes 10 of 147 digit-check valid HETUs — a Verhoeff pass is never HETU evidence.

Damm passes 17 of 147 and Luhn passes 8 of 147 digit-check valid HETUs — a bare algorithm pass is never HETU evidence.

A bare mod-31 computation accepts every base by construction — a computation pass is never HETU evidence.

alv accepts no HETU probe — a vat pass says nothing about an 11-character HETU.

ytunnus accepts no HETU probe — a businessid pass says nothing about an 11-character HETU.

is_gnd matches three of the four probes and is_pmid matches only the all-zero probe — idutils matches are never evidence.

No check character is ever missing — every base yields one; do not report dead-prefix findings.

compact does NOT strip inner spaces — a doc showing '131 052-308T' as a well-formed HETU is wrong.

compact does NOT strip a 'FI' prefix — 'FI131052-308T' is invalid, unlike a VAT number.

compact DOES uppercase — '131052a308t' is valid, the opposite of the IdNr family, where lowercase stays lowercase and fails.

format IS compact — a formatted wrong-check number is still wrong ('131052-308U' formats fine).

format('') is an empty string — an empty input formats to nothing, not to an error and not to spaces.

is_valid never raises on a ValidationError — but _calc_checksum raises ValueError on non-digit input, which is NOT a ValidationError.

The single-element container quirk: ['131052-308T'] validates — a list input is not necessarily invalid.

{'a': 1} raises InvalidFormat, not InvalidLength — dict inputs behave differently here than in the IdNr family.

Fullwidth digits validate; fullwidth letters, Arabic-Indic digits, and Devanagari digits fail.

Inner tabs, newlines, zero-width spaces, and NULs raise InvalidFormat — the regex fails, not a length leg.

A trailing tab or newline validates (stripped by .strip()); an inner tab or newline fails.

The tool is offline and static — it never queries a registry, a population register, or any network service.

Docs prose only: fenced code blocks are excluded, inline code counts.

NO-span removal: the wording below yields NOHETUVALIDATION only, never HETUVALIDATION:
```
does not validate hetu
```

Evidence must sit in ONE module — evidence split across two modules does not count.

Local definitions shadow imports — a locally defined validate() is not library evidence.

Subprocess calls invoking an external checker CLI are not evidence by design.

Test files count separately — evidence only in test files gives the MEDIUM variant, not a pass.

No .py files at all: a YES wording gives HIGH, a NO wording gives PASS — the asymmetry is deliberate.

The finding identifiers contain a claim wording after normalisation and must stay inside fenced code blocks in the README, never in prose.

The tool name contains a claim wording after normalisation and must stay inside fenced code blocks in the README, never in prose.

The README title must be a generic title such as "Finnish identity code claim audit", never the tool name.

The tool never claims it judges HETU numbers itself — it audits docs claims against code evidence.

A regex match is not a validation call (R252 precedent).

A length-only check is not a validity judgement — it has no date, individual-range, or check-character leg.

A digit-only check accepts '00000000000', which the library rejects on the date leg.

A date-only check is not a validity judgement — it has no individual-range or check-character leg.

A century-sign-only check is not a validity judgement — it has no date, individual-range, or check-character leg.

An individual-range-only check is not a validity judgement — it has no date or check-character leg.

A separator-position check is not a validity judgement — it has no date, individual-range, or check-character leg.

Computing a check character without comparing it is a computation, not a judgement.

A lookup call fetches a record over the network — it is not a static validity judgement of the string.

A generation call mints a number — it judges nothing about a pasted string.

A claim in a roadmap, changelog, or TODO with no code is docs-side only, never evidence-side.

A bare name reference without a Call is not evidence.

Syntax-invalid files give no evidence.

Symlinked files and directories are excluded.

Files under fixtures, docs, or examples path components, and test files, are excluded from production evidence.

The century sign is position 7 only — 'U' as a century sign means the 1900s, 'U' as a check character means remainder 26; do not conflate the two positions.

The check character is always one character from the 31-character table — a digit or a letter, never a missing value.

The HETU has a date leg, an individual-number leg, and a check-character leg — a doc claiming no date is encoded in a HETU is wrong.

The tool checks the string as pasted after compact — surrounding whitespace is stripped and letters are uppercased, inner whitespace is not.

Unicode spaces and dashes are mapped to ASCII and then stripped or placed; a zero-width space is not mapped and fails on format.

The 195-entry character map is shared stdnum.util behaviour, not hetu-specific.

Claims in docs prose are matched exactly — word boundaries, longest first, alphabetical tie-break — a near-miss wording is not a claim.

The tool's own self-audit must pass: no YES/NO wording in README prose outside fenced blocks, and the tool name and finding identifiers only inside fenced code blocks.
