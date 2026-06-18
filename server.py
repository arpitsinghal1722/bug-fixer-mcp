from mcp.server.fastmcp import FastMCP
import subprocess

mcp = FastMCP("Bug Fixer MCP")


@mcp.tool()
def read_errors():

    with open("logs/error.log","r") as f:

        return f.read()


@mcp.tool()
def create_branch(branch_name:str):

    result = subprocess.run(
        ["git","checkout","-b",branch_name],
        capture_output=True,
        text=True
    )

    return result.stdout + result.stderr


@mcp.tool()
def git_commit(message:str):

    subprocess.run(["git","add","."])

    result = subprocess.run(
        ["git","commit","-m",message],
        capture_output=True,
        text=True
    )

    return result.stdout + result.stderr


if __name__=="__main__":

    mcp.run(transport="stdio")