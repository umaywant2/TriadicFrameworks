# MCP Server Link Relation

**Canonical relation URI:**  
`https://www.triadicframeworks.org/rels/mcp-server`

**Rendered definition:**  
[https://www.triadicframeworks.org/rels/mcp-server](https://www.triadicframeworks.org/rels/mcp-server)

## Definition

The **mcp-server** relation identifies a resource that provides discovery information for an MCP server associated with the link context.

## Expected Targets

A target may provide machine-readable server metadata describing an MCP service and information needed to discover that service.

## Example

`Link: </.well-known/mcp/server-card.json>; rel="https://www.triadicframeworks.org/rels/mcp-server"`

## Processing

This URI defines a TriadicFrameworks extension relation type.

Clients should interpret the relation according to this definition and independently validate server metadata and service endpoints before using them.

## Status

TriadicFrameworks extension relation.
