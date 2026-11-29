# Service Authentication Link Relation

**Canonical relation URI:**  
`https://www.triadicframeworks.org/rels/service-auth`

**Rendered definition:**  
[https://www.triadicframeworks.org/rels/service-auth](https://www.triadicframeworks.org/rels/service-auth)

## Definition

The **service-auth** relation identifies a resource that describes authentication or authorization information for services associated with the link context.

## Expected Targets

A target may provide human-readable or machine-oriented information about service authentication, authorization, credentials, or related security requirements.

## Example

`Link: </auth.md>; rel="https://www.triadicframeworks.org/rels/service-auth"`

## Processing

This URI defines a TriadicFrameworks extension relation type.

Clients should interpret the relation according to this definition and independently validate authentication information and referenced endpoints before submitting credentials or authorization data.

## Status

TriadicFrameworks extension relation.
