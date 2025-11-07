from argparse import ArgumentParser


class BaseCommand:
    """
    Base class for CLI commands.
    Subclasses should override `add_arguments` to define command-line arguments
    and `handle` to implement the command's functionality.
    """

    def __init__(self, parser=None):
        self._parser = parser

    def _get_parser(self,**kwargs) -> ArgumentParser:
        """
        Retrieve the argument parser.
        If a parser is provided in kwargs, it is returned.
        Otherwise, the instance's parser is returned.
        Raises ValueError if no parser is set.
        
        :param parser: Optional parser passed via kwargs
        :return: ArgumentParser instance
        
        """
        if "parser" in kwargs:
            return kwargs.pop("parser")
        if self._parser is None:
            raise ValueError("Parser is not set.")
        return self._parser

    def add_arguments(self, **kwargs):
        """
        Add command-line arguments to the parser.
        Subclasses should override this method to define their arguments.
        :param parser: Optional parser passed via kwargs
        """
        parser = self._get_parser(**kwargs)
        return parser

    def handle(self, *args, **options):
        pass

    @classmethod
    def create_parser(cls, prog_name, subcommand):
        """Create and return an argument parser for the command."""
        parser = ArgumentParser(prog=f"{prog_name} {subcommand}")
        cls().add_arguments(parser)
        return parser

    @classmethod
    def run(cls, *args, **options):
        """Run the command with the given arguments and options."""
        parser = cls.create_parser(options.pop('prog_name', ''),
                                    options.pop('subcommand', ''))
        instance = cls(parser)
        return instance.handle(*args, **options)