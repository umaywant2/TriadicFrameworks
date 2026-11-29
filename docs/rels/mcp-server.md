# MCP Server Link Relation

**Canonical relation URI:**  
`https://www.triadicframeworks.org/rels/mcp-server`

## Definition

The **mcp-server** relation identifies a resource that provides discovery information for an MCP server associated with the link context.

## Expected Targets

A target may provide machine-readable server metadata describing an MCP service and information needed to discover that service.

## Example

~~~http
Link: </.well-known/mcp/ser~~r-card.json>; rel="https://www.triadicframeworks.org/rels/mcp-server~~~~~

## Processing

This URI defi~~s an extension relation type.

Cl~~nts should interpret the relation~~ccording to this definition and i~~ependently validate server metada~~ and service endpoints before usi~~ them.

## Status

TriadicFramewo~~s extension relation.
