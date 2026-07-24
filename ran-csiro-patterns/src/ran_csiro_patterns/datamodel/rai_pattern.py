# Auto generated from rai_pattern.yaml by pythongen.py version: 0.0.1
# Generation date: 2026-07-24T19:28:00
# Schema: rai_pattern
#
# id: https://w3id.org/ai-atlas-nexus/rai_pattern
# description: CSIRO Responsible AI Pattern Catalogue integration for AI Atlas Nexus
# license: https://creativecommons.org/publicdomain/zero/1.0/

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.dataclass_extensions_376 import dataclasses_init_fn_with_kwargs
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Date, String, Uri
from linkml_runtime.utils.metamodelcore import URI, XSDDate

metamodel_version = "1.7.0"
version = "0.1.0"

# Overwrite dataclasses _init_fn to add **kwargs in __init__
dataclasses._init_fn = dataclasses_init_fn_with_kwargs

# Namespaces
AIRO = CurieNamespace('airo', 'https://w3id.org/airo#')
CSIRO = CurieNamespace('csiro', 'https://research.csiro.au/ss/science/projects/responsible-ai-pattern-catalogue/')
DPV = CurieNamespace('dpv', 'https://w3id.org/dpv#')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
NEXUS = CurieNamespace('nexus', 'https://w3id.org/ai-atlas-nexus/')
SCHEMA = CurieNamespace('schema', 'http://schema.org/')
DEFAULT_ = NEXUS


# Types

# Class references
class EntityId(extended_str):
    pass


class EntryId(EntityId):
    pass


class RAIPatternId(EntryId):
    pass


class TaxonomyId(EntityId):
    pass


class PatternTaxonomyId(TaxonomyId):
    pass


class ConceptId(EntityId):
    pass


class ControlId(EntityId):
    pass


class RiskId(EntryId):
    pass


class RiskControlId(ControlId):
    pass


class PrincipleId(EntryId):
    pass


class StakeholderId(EntityId):
    pass


class AiLifecyclePhaseId(EntityId):
    pass


@dataclass(repr=False)
class Entity(YAMLRoot):
    """
    A generic entity
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = NEXUS["Entity"]
    class_class_curie: ClassVar[str] = "nexus:Entity"
    class_name: ClassVar[str] = "Entity"
    class_model_uri: ClassVar[URIRef] = NEXUS.Entity

    id: Union[str, EntityId] = None
    name: Optional[str] = None
    description: Optional[str] = None
    url: Optional[Union[str, URI]] = None
    dateCreated: Optional[Union[str, XSDDate]] = None
    dateModified: Optional[Union[str, XSDDate]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, EntityId):
            self.id = EntityId(self.id)

        if self.name is not None and not isinstance(self.name, str):
            self.name = str(self.name)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.url is not None and not isinstance(self.url, URI):
            self.url = URI(self.url)

        if self.dateCreated is not None and not isinstance(self.dateCreated, XSDDate):
            self.dateCreated = XSDDate(self.dateCreated)

        if self.dateModified is not None and not isinstance(self.dateModified, XSDDate):
            self.dateModified = XSDDate(self.dateModified)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Entry(Entity):
    """
    An entry with metadata
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = NEXUS["Entry"]
    class_class_curie: ClassVar[str] = "nexus:Entry"
    class_name: ClassVar[str] = "Entry"
    class_model_uri: ClassVar[URIRef] = NEXUS.Entry

    id: Union[str, EntryId] = None
    isDefinedByTaxonomy: Optional[str] = None
    hasDocumentation: Optional[str] = None
    type: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.isDefinedByTaxonomy is not None and not isinstance(self.isDefinedByTaxonomy, str):
            self.isDefinedByTaxonomy = str(self.isDefinedByTaxonomy)

        if self.hasDocumentation is not None and not isinstance(self.hasDocumentation, str):
            self.hasDocumentation = str(self.hasDocumentation)

        self.type = str(self.class_name)

        super().__post_init__(**kwargs)
        self.unknown_type = str(self.class_name)


    def __new__(cls, *args, **kwargs):

        type_designator = "type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class RAIPattern(Entry):
    """
    A Responsible AI pattern from the CSIRO catalogue. Patterns are reusable solutions to recurring AI governance,
    process, or product design challenges. Note: pattern descriptions are NOT stored in this graph per CC BY-NC-ND 4.0
    license. Full descriptions are available at
    https://research.csiro.au/ss/science/projects/responsible-ai-pattern-catalogue/
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = CSIRO["RAIPattern"]
    class_class_curie: ClassVar[str] = "csiro:RAIPattern"
    class_name: ClassVar[str] = "RAIPattern"
    class_model_uri: ClassVar[URIRef] = NEXUS.RAIPattern

    id: Union[str, RAIPatternId] = None
    patternType: Union[str, "PatternType"] = None
    sourceUrl: Union[str, URI] = None
    hasPrinciple: Optional[Union[str, List[str]]] = empty_list()
    mitigatesRisk: Optional[Union[Union[str, RiskId], List[Union[str, RiskId]]]] = empty_list()
    satisfiesControl: Optional[Union[Union[str, RiskControlId], List[Union[str, RiskControlId]]]] = empty_list()
    appliesToLifecyclePhase: Optional[Union[Union[str, AiLifecyclePhaseId], List[Union[str, AiLifecyclePhaseId]]]] = empty_list()
    relatedPattern: Optional[Union[Union[str, RAIPatternId], List[Union[str, RAIPatternId]]]] = empty_list()
    hasStakeholder: Optional[Union[Union[str, StakeholderId], List[Union[str, StakeholderId]]]] = empty_list()
    isDefinedByTaxonomy: Optional[Union[str, PatternTaxonomyId]] = None
    patternLevel: Optional[Union[str, "PatternLevel"]] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RAIPatternId):
            self.id = RAIPatternId(self.id)

        if self._is_empty(self.patternType):
            self.MissingRequiredField("patternType")
        if not isinstance(self.patternType, PatternType):
            self.patternType = PatternType(self.patternType)

        if self._is_empty(self.sourceUrl):
            self.MissingRequiredField("sourceUrl")
        if not isinstance(self.sourceUrl, URI):
            self.sourceUrl = URI(self.sourceUrl)

        if not isinstance(self.hasPrinciple, list):
            self.hasPrinciple = [self.hasPrinciple] if self.hasPrinciple is not None else []
        self.hasPrinciple = [v if isinstance(v, str) else str(v) for v in self.hasPrinciple]

        if not isinstance(self.mitigatesRisk, list):
            self.mitigatesRisk = [self.mitigatesRisk] if self.mitigatesRisk is not None else []
        self.mitigatesRisk = [v if isinstance(v, RiskId) else RiskId(v) for v in self.mitigatesRisk]

        if not isinstance(self.satisfiesControl, list):
            self.satisfiesControl = [self.satisfiesControl] if self.satisfiesControl is not None else []
        self.satisfiesControl = [v if isinstance(v, RiskControlId) else RiskControlId(v) for v in self.satisfiesControl]

        if not isinstance(self.appliesToLifecyclePhase, list):
            self.appliesToLifecyclePhase = [self.appliesToLifecyclePhase] if self.appliesToLifecyclePhase is not None else []
        self.appliesToLifecyclePhase = [v if isinstance(v, AiLifecyclePhaseId) else AiLifecyclePhaseId(v) for v in self.appliesToLifecyclePhase]

        if not isinstance(self.relatedPattern, list):
            self.relatedPattern = [self.relatedPattern] if self.relatedPattern is not None else []
        self.relatedPattern = [v if isinstance(v, RAIPatternId) else RAIPatternId(v) for v in self.relatedPattern]

        if not isinstance(self.hasStakeholder, list):
            self.hasStakeholder = [self.hasStakeholder] if self.hasStakeholder is not None else []
        self.hasStakeholder = [v if isinstance(v, StakeholderId) else StakeholderId(v) for v in self.hasStakeholder]

        if self.isDefinedByTaxonomy is not None and not isinstance(self.isDefinedByTaxonomy, PatternTaxonomyId):
            self.isDefinedByTaxonomy = PatternTaxonomyId(self.isDefinedByTaxonomy)

        if self.patternLevel is not None and not isinstance(self.patternLevel, PatternLevel):
            self.patternLevel = PatternLevel(self.patternLevel)

        super().__post_init__(**kwargs)
        self.unknown_type = str(self.class_name)


@dataclass(repr=False)
class Taxonomy(Entity):
    """
    A taxonomy of entities
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = NEXUS["Taxonomy"]
    class_class_curie: ClassVar[str] = "nexus:Taxonomy"
    class_name: ClassVar[str] = "Taxonomy"
    class_model_uri: ClassVar[URIRef] = NEXUS.Taxonomy

    id: Union[str, TaxonomyId] = None
    version: Optional[str] = None
    hasDocumentation: Optional[str] = None
    hasLicense: Optional[str] = None
    type: Optional[str] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self.version is not None and not isinstance(self.version, str):
            self.version = str(self.version)

        if self.hasDocumentation is not None and not isinstance(self.hasDocumentation, str):
            self.hasDocumentation = str(self.hasDocumentation)

        if self.hasLicense is not None and not isinstance(self.hasLicense, str):
            self.hasLicense = str(self.hasLicense)

        self.type = str(self.class_name)

        super().__post_init__(**kwargs)
        self.unknown_type = str(self.class_name)


    def __new__(cls, *args, **kwargs):

        type_designator = "type"
        if not type_designator in kwargs:
            return super().__new__(cls,*args,**kwargs)
        else:
            type_designator_value = kwargs[type_designator]
            target_cls = cls._class_for("class_name", type_designator_value)


            if target_cls is None:
                raise ValueError(f"Wrong type designator value: class {cls.__name__} "
                                 f"has no subclass with ['class_name']='{kwargs[type_designator]}'")
            return super().__new__(target_cls,*args,**kwargs)



@dataclass(repr=False)
class PatternTaxonomy(Taxonomy):
    """
    The CSIRO Responsible AI Pattern Catalogue
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = CSIRO["PatternTaxonomy"]
    class_class_curie: ClassVar[str] = "csiro:PatternTaxonomy"
    class_name: ClassVar[str] = "PatternTaxonomy"
    class_model_uri: ClassVar[URIRef] = NEXUS.PatternTaxonomy

    id: Union[str, PatternTaxonomyId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PatternTaxonomyId):
            self.id = PatternTaxonomyId(self.id)

        super().__post_init__(**kwargs)
        self.unknown_type = str(self.class_name)


@dataclass(repr=False)
class Concept(Entity):
    """
    A concept
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = NEXUS["Concept"]
    class_class_curie: ClassVar[str] = "nexus:Concept"
    class_name: ClassVar[str] = "Concept"
    class_model_uri: ClassVar[URIRef] = NEXUS.Concept

    id: Union[str, ConceptId] = None

@dataclass(repr=False)
class Control(Entity):
    """
    A measure that maintains and/or modifies risk
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = NEXUS["Control"]
    class_class_curie: ClassVar[str] = "nexus:Control"
    class_name: ClassVar[str] = "Control"
    class_model_uri: ClassVar[URIRef] = NEXUS.Control

    id: Union[str, ControlId] = None

@dataclass(repr=False)
class Risk(Entry):
    """
    An AI risk
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AIRO["Risk"]
    class_class_curie: ClassVar[str] = "airo:Risk"
    class_name: ClassVar[str] = "Risk"
    class_model_uri: ClassVar[URIRef] = NEXUS.Risk

    id: Union[str, RiskId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RiskId):
            self.id = RiskId(self.id)

        super().__post_init__(**kwargs)
        self.unknown_type = str(self.class_name)


@dataclass(repr=False)
class RiskControl(Control):
    """
    A measure that mitigates risk
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AIRO["RiskControl"]
    class_class_curie: ClassVar[str] = "airo:RiskControl"
    class_name: ClassVar[str] = "RiskControl"
    class_model_uri: ClassVar[URIRef] = NEXUS.RiskControl

    id: Union[str, RiskControlId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, RiskControlId):
            self.id = RiskControlId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Principle(Entry):
    """
    A principle or value
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = DPV["Principle"]
    class_class_curie: ClassVar[str] = "dpv:Principle"
    class_name: ClassVar[str] = "Principle"
    class_model_uri: ClassVar[URIRef] = NEXUS.Principle

    id: Union[str, PrincipleId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, PrincipleId):
            self.id = PrincipleId(self.id)

        super().__post_init__(**kwargs)
        self.unknown_type = str(self.class_name)


@dataclass(repr=False)
class Stakeholder(Entity):
    """
    A stakeholder
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AIRO["Stakeholder"]
    class_class_curie: ClassVar[str] = "airo:Stakeholder"
    class_name: ClassVar[str] = "Stakeholder"
    class_model_uri: ClassVar[URIRef] = NEXUS.Stakeholder

    id: Union[str, StakeholderId] = None

    def __post_init__(self, *_: List[str], **kwargs: Dict[str, Any]):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, StakeholderId):
            self.id = StakeholderId(self.id)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AiLifecyclePhase(Entity):
    """
    A phase of the AI lifecycle
    """
    _inherited_slots: ClassVar[List[str]] = []

    class_class_uri: ClassVar[URIRef] = AIRO["AILifecyclePhase"]
    class_class_curie: ClassVar[str] = "airo:AILifecyclePhase"
    class_name: ClassVar[str] = "AiLifecyclePhase"
    class_model_uri: ClassVar[URIRef] = NEXUS.AiLifecyclePhase

    id: Union[str, AiLifecyclePhaseId] = None

# Enumerations
class PatternType(EnumDefinitionImpl):
    """
    Classification of pattern by type
    """
    governance = PermissibleValue(
        text="governance",
        description="Governance patterns address organizational structures, processes, and policies")
    process = PermissibleValue(
        text="process",
        description="Process patterns address governance and process patterns")
    product = PermissibleValue(
        text="product",
        description="Product patterns address design and implementation patterns")

    _defn = EnumDefinition(
        name="PatternType",
        description="Classification of pattern by type",
    )

class PatternLevel(EnumDefinitionImpl):
    """
    Scope level at which the pattern typically applies
    """
    industry = PermissibleValue(
        text="industry",
        description="Patterns applicable across industry sectors")
    organization = PermissibleValue(
        text="organization",
        description="Patterns applicable within an organization")
    team = PermissibleValue(
        text="team",
        description="Patterns applicable to a team or project")

    _defn = EnumDefinition(
        name="PatternLevel",
        description="Scope level at which the pattern typically applies",
    )

# Slots
class slots:
    pass

slots.mitigatesRisk = Slot(uri=NEXUS.mitigatesRisk, name="mitigatesRisk", curie=NEXUS.curie('mitigatesRisk'),
                   model_uri=NEXUS.mitigatesRisk, domain=RAIPattern, range=Optional[Union[Union[str, RiskId], List[Union[str, RiskId]]]])

slots.satisfiesControl = Slot(uri=NEXUS.satisfiesControl, name="satisfiesControl", curie=NEXUS.curie('satisfiesControl'),
                   model_uri=NEXUS.satisfiesControl, domain=RAIPattern, range=Optional[Union[Union[str, RiskControlId], List[Union[str, RiskControlId]]]])

slots.appliesToLifecyclePhase = Slot(uri=NEXUS.appliesToLifecyclePhase, name="appliesToLifecyclePhase", curie=NEXUS.curie('appliesToLifecyclePhase'),
                   model_uri=NEXUS.appliesToLifecyclePhase, domain=RAIPattern, range=Optional[Union[Union[str, AiLifecyclePhaseId], List[Union[str, AiLifecyclePhaseId]]]])

slots.relatedPattern = Slot(uri=NEXUS.relatedPattern, name="relatedPattern", curie=NEXUS.curie('relatedPattern'),
                   model_uri=NEXUS.relatedPattern, domain=RAIPattern, range=Optional[Union[Union[str, RAIPatternId], List[Union[str, RAIPatternId]]]])

slots.id = Slot(uri=SCHEMA.identifier, name="id", curie=SCHEMA.curie('identifier'),
                   model_uri=NEXUS.id, domain=None, range=URIRef)

slots.name = Slot(uri=SCHEMA.name, name="name", curie=SCHEMA.curie('name'),
                   model_uri=NEXUS.name, domain=None, range=Optional[str])

slots.description = Slot(uri=SCHEMA.description, name="description", curie=SCHEMA.curie('description'),
                   model_uri=NEXUS.description, domain=None, range=Optional[str])

slots.url = Slot(uri=SCHEMA.url, name="url", curie=SCHEMA.curie('url'),
                   model_uri=NEXUS.url, domain=None, range=Optional[Union[str, URI]])

slots.dateCreated = Slot(uri=SCHEMA.dateCreated, name="dateCreated", curie=SCHEMA.curie('dateCreated'),
                   model_uri=NEXUS.dateCreated, domain=None, range=Optional[Union[str, XSDDate]])

slots.dateModified = Slot(uri=SCHEMA.dateModified, name="dateModified", curie=SCHEMA.curie('dateModified'),
                   model_uri=NEXUS.dateModified, domain=None, range=Optional[Union[str, XSDDate]])

slots.version = Slot(uri=NEXUS.version, name="version", curie=NEXUS.curie('version'),
                   model_uri=NEXUS.version, domain=None, range=Optional[str])

slots.hasDocumentation = Slot(uri=NEXUS.hasDocumentation, name="hasDocumentation", curie=NEXUS.curie('hasDocumentation'),
                   model_uri=NEXUS.hasDocumentation, domain=None, range=Optional[str])

slots.hasLicense = Slot(uri=NEXUS.hasLicense, name="hasLicense", curie=NEXUS.curie('hasLicense'),
                   model_uri=NEXUS.hasLicense, domain=None, range=Optional[str])

slots.isDefinedByTaxonomy = Slot(uri=NEXUS.isDefinedByTaxonomy, name="isDefinedByTaxonomy", curie=NEXUS.curie('isDefinedByTaxonomy'),
                   model_uri=NEXUS.isDefinedByTaxonomy, domain=None, range=Optional[str])

slots.hasPrinciple = Slot(uri=NEXUS.hasPrinciple, name="hasPrinciple", curie=NEXUS.curie('hasPrinciple'),
                   model_uri=NEXUS.hasPrinciple, domain=None, range=Optional[Union[str, List[str]]])

slots.hasStakeholder = Slot(uri=NEXUS.hasStakeholder, name="hasStakeholder", curie=NEXUS.curie('hasStakeholder'),
                   model_uri=NEXUS.hasStakeholder, domain=None, range=Optional[Union[str, List[str]]])

slots.rAIPattern__patternType = Slot(uri=NEXUS.patternType, name="rAIPattern__patternType", curie=NEXUS.curie('patternType'),
                   model_uri=NEXUS.rAIPattern__patternType, domain=None, range=Union[str, "PatternType"])

slots.rAIPattern__patternLevel = Slot(uri=NEXUS.patternLevel, name="rAIPattern__patternLevel", curie=NEXUS.curie('patternLevel'),
                   model_uri=NEXUS.rAIPattern__patternLevel, domain=None, range=Optional[Union[str, "PatternLevel"]])

slots.rAIPattern__sourceUrl = Slot(uri=NEXUS.sourceUrl, name="rAIPattern__sourceUrl", curie=NEXUS.curie('sourceUrl'),
                   model_uri=NEXUS.rAIPattern__sourceUrl, domain=None, range=Union[str, URI])

slots.entry__type = Slot(uri=NEXUS.type, name="entry__type", curie=NEXUS.curie('type'),
                   model_uri=NEXUS.entry__type, domain=None, range=Optional[str])

slots.taxonomy__type = Slot(uri=NEXUS.type, name="taxonomy__type", curie=NEXUS.curie('type'),
                   model_uri=NEXUS.taxonomy__type, domain=None, range=Optional[str])

slots.RAIPattern_hasPrinciple = Slot(uri=NEXUS.hasPrinciple, name="RAIPattern_hasPrinciple", curie=NEXUS.curie('hasPrinciple'),
                   model_uri=NEXUS.RAIPattern_hasPrinciple, domain=RAIPattern, range=Optional[Union[str, List[str]]])

slots.RAIPattern_mitigatesRisk = Slot(uri=NEXUS.mitigatesRisk, name="RAIPattern_mitigatesRisk", curie=NEXUS.curie('mitigatesRisk'),
                   model_uri=NEXUS.RAIPattern_mitigatesRisk, domain=RAIPattern, range=Optional[Union[Union[str, RiskId], List[Union[str, RiskId]]]])

slots.RAIPattern_satisfiesControl = Slot(uri=NEXUS.satisfiesControl, name="RAIPattern_satisfiesControl", curie=NEXUS.curie('satisfiesControl'),
                   model_uri=NEXUS.RAIPattern_satisfiesControl, domain=RAIPattern, range=Optional[Union[Union[str, RiskControlId], List[Union[str, RiskControlId]]]])

slots.RAIPattern_appliesToLifecyclePhase = Slot(uri=NEXUS.appliesToLifecyclePhase, name="RAIPattern_appliesToLifecyclePhase", curie=NEXUS.curie('appliesToLifecyclePhase'),
                   model_uri=NEXUS.RAIPattern_appliesToLifecyclePhase, domain=RAIPattern, range=Optional[Union[Union[str, AiLifecyclePhaseId], List[Union[str, AiLifecyclePhaseId]]]])

slots.RAIPattern_relatedPattern = Slot(uri=NEXUS.relatedPattern, name="RAIPattern_relatedPattern", curie=NEXUS.curie('relatedPattern'),
                   model_uri=NEXUS.RAIPattern_relatedPattern, domain=RAIPattern, range=Optional[Union[Union[str, RAIPatternId], List[Union[str, RAIPatternId]]]])

slots.RAIPattern_hasStakeholder = Slot(uri=NEXUS.hasStakeholder, name="RAIPattern_hasStakeholder", curie=NEXUS.curie('hasStakeholder'),
                   model_uri=NEXUS.RAIPattern_hasStakeholder, domain=RAIPattern, range=Optional[Union[Union[str, StakeholderId], List[Union[str, StakeholderId]]]])

slots.RAIPattern_isDefinedByTaxonomy = Slot(uri=NEXUS.isDefinedByTaxonomy, name="RAIPattern_isDefinedByTaxonomy", curie=NEXUS.curie('isDefinedByTaxonomy'),
                   model_uri=NEXUS.RAIPattern_isDefinedByTaxonomy, domain=RAIPattern, range=Optional[Union[str, PatternTaxonomyId]])
