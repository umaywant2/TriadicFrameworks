# Agent Skills Link Relation

**Canonical relation URI:**  
`https://www.triadicframeworks.org/rels/agent-skills`

**Rendered definition:**  
[https://www.triadicframeworks.org/rels/agent-skills](https://www.triadicframeworks.org/rels/agent-skills)

## Definition

The **agent-skills** relation identifies a resource that describes agent skills or capabilities associated with the link context.

## Expected Targets

A target may provide an agent-skills index, skill manifest, skill definition, or other machine-readable description of an available skill.

## Example

`Link: </.well-known/agent-skills/index.json>; rel="https://www.triadicframeworks.org/rels/agent-skills"`

## Processing

This URI defines a TriadicFrameworks extension relation type.

Clients should interpret the relation according to this definition and independently validate any retrieved target before using it.

## Status

TriadicFrameworks extension relation.
